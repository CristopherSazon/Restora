from functools import wraps

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from apps.orders.models import Order


def staff_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            login_url = reverse("staff-login")
            return redirect(f"{login_url}?next={request.get_full_path()}")
        return view(request, *args, **kwargs)

    return wrapped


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


@staff_required
def board(request):
    orders = list(
        Order.objects.select_related("table").prefetch_related("lines").order_by("created_at")
    )
    columns = [
        {
            "value": status.value,
            "label": status.label,
            "orders": [order for order in orders if order.status == status.value],
        }
        for status in Order.Status
    ]
    return render(request, "staff/board.html", {"columns": columns})


@staff_required
@require_POST
def move_order(request, order_id):
    status = request.POST.get("status", "")
    if status not in Order.Status.values:
        return JsonResponse({"error": "Choose a column on the board."}, status=400)
    order = get_object_or_404(Order, id=order_id)
    order.status = status
    order.save(update_fields=["status"])
    return JsonResponse({"status": order.status, "label": order.get_status_display()})


@require_POST
def logout_page(request):
    logout(request)
    return redirect("staff-login")
