from apps.tables.models import Table
from apps.tables.services.access import forget_table, remember_table, table_from_session


class GuestError(Exception):
    def __init__(self, message):
        self.message = message


def open_scanned_table(request, token):
    table = Table.objects.filter(token=token).first()
    if table is None:
        forget_table(request)
        return
    remember_table(request, table)


def call_waiter(request, number):
    table = _guest_table(request, number)
    table.needs_waiter = True
    table.save(update_fields=["needs_waiter"])


def request_payment(request, number):
    table = _guest_table(request, number)
    if table.status != Table.Status.ORDER_PLACED:
        raise GuestError("This table has not placed an order.")
    latest = table.orders.first()
    if latest is not None and latest.paid:
        raise GuestError("This order is already paid.")
    table.needs_payment = True
    table.save(update_fields=["needs_payment"])


def _guest_table(request, number):
    table = table_from_session(request)
    if table is None or table.number != number:
        raise GuestError("Scan your table’s QR code.")
    return table
