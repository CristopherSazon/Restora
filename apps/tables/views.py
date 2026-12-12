from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST

from apps.tables.models import Table


@require_POST
def call_waiter(request, number):
    table = get_object_or_404(Table, number=number)
    table.needs_waiter = True
    table.save(update_fields=["needs_waiter"])
    return redirect(f"/?table={table.number}")
