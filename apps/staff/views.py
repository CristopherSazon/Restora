from functools import wraps

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from apps.menu.models import MenuItem
from apps.orders.models import Order
from apps.staff.brief import day_report, floor_line, kitchen_note
from apps.staff.seed import READONLY_GROUP
from apps.tables.models import Table, new_token


def staff_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            login_url = reverse("staff-login")
            return redirect(f"{login_url}?next={request.get_full_path()}")
        return view(request, *args, **kwargs)

    return wrapped


def can_change_board(user):
    return not user.groups.filter(name=READONLY_GROUP).exists()


def changes_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not can_change_board(request.user):
            return JsonResponse({"error": "This sign-in can only look."}, status=403)
        return view(request, *args, **kwargs)

    return staff_required(wrapped)


def login_page(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect("staff-board")
    error = ""
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST.get("username", ""),
            password=request.POST.get("password", ""),
        )
        if user is None or not user.is_staff:
            error = "That sign-in was not recognized."
        else:
            login(request, user)
            return redirect(_next_url(request))
    return render(
        request,
        "staff/login.html",
        {"error": error, "next": _safe_next(request)},
    )


def _next_url(request):
    return _safe_next(request) or reverse("staff-board")


def _safe_next(request):
    target = request.POST.get("next") or request.GET.get("next") or ""
    if url_has_allowed_host_and_scheme(target, allowed_hosts={request.get_host()}):
        return target
    return ""


OVERVIEW_STATUSES = (
    Table.Status.READY,
    Table.Status.OCCUPIED,
    Table.Status.NEEDS_CLEANING,
)
KITCHEN_LINE = {
    Order.Status.RECEIVED: "Order received",
    Order.Status.PREPARING: "Order preparing",
    Order.Status.READY: "Order ready",
    Order.Status.COMPLETED: "Order served",
}


COLUMN_COPY = {
    Order.Status.RECEIVED: ("Received", "Waiting to be started", Order.Status.PREPARING, "Start preparing"),
    Order.Status.PREPARING: ("Preparing", "Being made with care", Order.Status.READY, "Mark as ready"),
    Order.Status.READY: ("Ready", "Ready for the table", Order.Status.COMPLETED, "Complete order"),
    Order.Status.COMPLETED: ("Completed", "Served and closed", "", ""),
    Order.Status.CANCELLED: ("Cancelled", "No longer needed", "", ""),
}


@staff_required
def board(request):
    orders = list(
        Order.objects.select_related("table").prefetch_related("lines").order_by("created_at")
    )
    tables = list(Table.objects.prefetch_related("orders__lines"))
    open_statuses = {"received", "preparing", "ready"}
    for table in tables:
        table_orders = list(table.orders.all())
        open_order = next(
            (order for order in table_orders if order.status in open_statuses),
            None,
        )
        shown_order = open_order or (table_orders[0] if table_orders else None)
        table.payment_order = shown_order
        kitchen_line = KITCHEN_LINE.get(shown_order.status, "") if shown_order else ""
        if (
            shown_order is not None
            and shown_order.paid
            and shown_order.status == Order.Status.COMPLETED
        ):
            kitchen_line = ""
        table.kitchen_line = kitchen_line
        table.overview_status = (
            Table.Status.OCCUPIED
            if table.status == Table.Status.ORDER_PLACED
            else table.status
        )
    columns = []
    for status in Order.Status:
        heading, note, advance, advance_label = COLUMN_COPY[status]
        columns.append(
            {
                "value": status.value,
                "heading": heading,
                "note": note,
                "advance": advance,
                "advance_label": advance_label,
                "history": status in {Order.Status.COMPLETED, Order.Status.CANCELLED},
                "orders": [order for order in orders if order.status == status.value],
            }
        )
    table_counts = [
        {
            "value": status.value,
            "label": status.label,
            "count": sum(table.overview_status == status.value for table in tables),
        }
        for status in OVERVIEW_STATUSES
    ]
    active_count = sum(len(column["orders"]) for column in columns if not column["history"])
    items_by_name = {item.name: item for item in MenuItem.objects.all()}
    for order in orders:
        order.kitchen_note = kitchen_note(order, items_by_name)
    for table in tables:
        if table.payment_order is not None:
            table.payment_order.kitchen_note = kitchen_note(table.payment_order, items_by_name)
    today = timezone.localdate()
    todays_orders = [
        order
        for order in orders
        if timezone.localtime(order.created_at).date() == today
    ]
    return render(
        request,
        "staff/board.html",
        {
            "columns": columns,
            "tables": tables,
            "table_counts": table_counts,
            "active_count": active_count,
            "status_choices": [(status.value, status.label) for status in OVERVIEW_STATUSES],
            "floor_line": floor_line(tables, orders),
            "day_report": day_report(todays_orders, tables),
            "readonly": not can_change_board(request.user),
        },
    )


@changes_required
@require_POST
def move_order(request, order_id):
    status = request.POST.get("status", "")
    if status not in Order.Status.values:
        return JsonResponse({"error": "Choose a column on the board."}, status=400)
    order = get_object_or_404(Order, id=order_id)
    if status == Order.Status.CANCELLED and order.status != Order.Status.RECEIVED:
        return JsonResponse({"error": "Only a received order can be cancelled."}, status=400)
    order.status = status
    order.save(update_fields=["status"])
    return JsonResponse({"status": order.status, "label": order.get_status_display()})


@changes_required
@require_POST
def mark_order_paid(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    order.paid = True
    order.save(update_fields=["paid"])
    table = order.table
    table.status = Table.Status.NEEDS_CLEANING
    table.needs_payment = False
    table.ordering_key = ""
    table.save(update_fields=["status", "needs_payment", "ordering_key"])
    return JsonResponse({"paid": True})


@changes_required
@require_POST
def update_table(request, number):
    status = request.POST.get("status", "")
    if status not in Table.Status.values:
        return JsonResponse({"error": "Choose a status for the table."}, status=400)
    table = get_object_or_404(Table, number=number)
    table.status = status
    fields = ["status"]
    if status in {Table.Status.READY, Table.Status.NEEDS_CLEANING}:
        table.ordering_key = ""
        fields.append("ordering_key")
    table.save(update_fields=fields)
    return JsonResponse({"status": table.status, "label": table.get_status_display()})


@changes_required
@require_POST
def clear_waiter(request, number):
    table = get_object_or_404(Table, number=number)
    table.needs_waiter = False
    table.save(update_fields=["needs_waiter"])
    return redirect("staff-board")


@changes_required
@require_POST
def clear_payment(request, number):
    table = get_object_or_404(Table, number=number)
    table.needs_payment = False
    table.save(update_fields=["needs_payment"])
    return redirect("staff-board")


@staff_required
def table_codes(request):
    if not can_change_board(request.user):
        return redirect("staff-board")
    tables = list(Table.objects.all())
    for table in tables:
        table.scan_url = request.build_absolute_uri(reverse("scan-table", args=[table.token]))
    return render(request, "staff/codes.html", {"tables": tables})


@changes_required
@require_POST
def replace_table_codes(request):
    for table in Table.objects.all():
        table.token = new_token()
        table.ordering_key = ""
        table.save(update_fields=["token", "ordering_key"])
    return redirect("staff-table-codes")


@require_POST
def logout_page(request):
    logout(request)
    return redirect("staff-login")
