from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from apps.tables.models import Table


@require_POST
def call_waiter(request, number):
    table = get_object_or_404(Table, number=number)
    table.needs_waiter = True
    table.save(update_fields=["needs_waiter"])
    return redirect(f"/?table={table.number}")


@require_POST
def request_payment(request, number):
    table = get_object_or_404(Table, number=number)
    if table.status != Table.Status.ORDER_PLACED:
        return HttpResponseBadRequest("This table has not placed an order.")
    table.needs_payment = True
    table.save(update_fields=["needs_payment"])
    return redirect(f"/?table={table.number}")
