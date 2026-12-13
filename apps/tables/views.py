from django.http import HttpResponseBadRequest
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.tables.services import (
    GuestError,
    call_waiter as call_waiter_for,
    open_scanned_table,
    request_payment as request_payment_for,
)


def scan(request, token):
    open_scanned_table(request, token)
    return redirect("home")


@require_POST
def call_waiter(request, number):
    try:
        call_waiter_for(request, number)
    except GuestError as error:
        return HttpResponseBadRequest(error.message)
    return redirect("home")


@require_POST
def request_payment(request, number):
    try:
        request_payment_for(request, number)
    except GuestError as error:
        return HttpResponseBadRequest(error.message)
    return redirect("home")
