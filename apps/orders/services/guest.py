from apps.orders.models import Order
from apps.orders.services.placing import PlaceOrderError, place_order, read_items
from apps.tables.models import Table
from apps.tables.services.access import guest_can_order, table_from_session

STATUS_NOTE = {
    Order.Status.RECEIVED: (
        "Your order has been saved. Kitchen notifications are not connected yet, "
        "so please let a staff member know."
    ),
}


def place_for_guest(request, raw):
    if request.user.is_authenticated and request.user.is_staff:
        raise PlaceOrderError("Staff cannot place an order.")
    table = table_from_session(request)
    if table is None:
        raise PlaceOrderError("Scan your table’s QR code.")
    if (
        table.status in {Table.Status.READY, Table.Status.OCCUPIED}
        and table.submitted_order() is None
        and not guest_can_order(request, table)
    ):
        raise PlaceOrderError("Someone else is ordering for this table.")
    return place_order(table.number, read_items(raw))


def order_for_page(order_id):
    return (
        Order.objects.filter(id=order_id)
        .select_related("table")
        .prefetch_related("lines")
        .first()
    )


def order_note(order):
    return STATUS_NOTE.get(
        order.status,
        "This page checks for status updates automatically.",
    )
