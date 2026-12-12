from django.http import HttpResponseBadRequest
from django.shortcuts import redirect
from django.views.decorators.http import require_POST

from apps.tables.access import remember_table, table_from_session
from apps.tables.models import Table


def scan(request, token):
    table = Table.objects.filter(token=token).first()
    if table is None:
        request.session.pop("table_token", None)
        return redirect("home")
    remember_table(request, table)
    return redirect("home")


def _guest_table(request, number):
    table = table_from_session(request)
    if table is None or table.number != number:
        return None
    return table


@require_POST
def call_waiter(request, number):
    table = _guest_table(request, number)
    if table is None:
        return HttpResponseBadRequest("Scan your table’s QR code.")
    table.needs_waiter = True
    table.save(update_fields=["needs_waiter"])
    return redirect("home")


@require_POST
def request_payment(request, number):
    table = _guest_table(request, number)
    if table is None:
        return HttpResponseBadRequest("Scan your table’s QR code.")
    if table.status != Table.Status.ORDER_PLACED:
        return HttpResponseBadRequest("This table has not placed an order.")
    latest = table.orders.first()
    if latest is not None and latest.paid:
        return HttpResponseBadRequest("This order is already paid.")
    table.needs_payment = True
    table.save(update_fields=["needs_payment"])
    return redirect("home")
