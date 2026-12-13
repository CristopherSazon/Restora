from functools import wraps

from django.contrib.auth import login, logout
from django.http import Http404, JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from apps.staff.services import (
    BoardError,
    board_context,
    can_change_board,
    change_order_status,
    change_table_status,
    clear_payment as clear_payment_flag,
    clear_waiter as clear_waiter_flag,
    mark_paid,
    replace_table_codes as replace_codes,
    staff_for_login,
    tables_for_codes,
)


def staff_required(view):
    @wraps(view)
    def wrapped(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            login_url = reverse("staff-login")
            return redirect(f"{login_url}?next={request.get_full_path()}")
        return view(request, *args, **kwargs)

    return wrapped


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
        user = staff_for_login(
            request,
            request.POST.get("username", ""),
            request.POST.get("password", ""),
        )
        if user is None:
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
    return render(request, "staff/board.html", board_context(request.user))


@changes_required
@require_POST
def move_order(request, order_id):
    try:
        result = change_order_status(order_id, request.POST.get("status", ""))
    except BoardError as error:
        return JsonResponse({"error": error.message}, status=400)
    except LookupError:
        raise Http404
    return JsonResponse(result)


@changes_required
@require_POST
def mark_order_paid(request, order_id):
    try:
        result = mark_paid(order_id)
    except LookupError:
        raise Http404
    return JsonResponse(result)


@changes_required
@require_POST
def update_table(request, number):
    try:
        result = change_table_status(number, request.POST.get("status", ""))
    except BoardError as error:
        return JsonResponse({"error": error.message}, status=400)
    except LookupError:
        raise Http404
    return JsonResponse(result)


@changes_required
@require_POST
def clear_waiter(request, number):
    try:
        clear_waiter_flag(number)
    except LookupError:
        raise Http404
    return redirect("staff-board")


@changes_required
@require_POST
def clear_payment(request, number):
    try:
        clear_payment_flag(number)
    except LookupError:
        raise Http404
    return redirect("staff-board")


@staff_required
def table_codes(request):
    if not can_change_board(request.user):
        return redirect("staff-board")
    tables = tables_for_codes()
    for table in tables:
        table.scan_url = request.build_absolute_uri(reverse("scan-table", args=[table.token]))
    return render(request, "staff/codes.html", {"tables": tables})


@changes_required
@require_POST
def replace_table_codes(request):
    replace_codes()
    return redirect("staff-table-codes")


@require_POST
def logout_page(request):
    logout(request)
    return redirect("staff-login")
