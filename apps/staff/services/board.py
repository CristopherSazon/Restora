from django.utils import timezone

from apps.menu.models import MenuItem
from apps.orders.models import Order
from apps.staff.services.brief import day_report, floor_line, kitchen_note
from apps.staff.services.auth import can_change_board
from apps.tables.models import Table, new_token


class BoardError(Exception):
    def __init__(self, message):
        self.message = message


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
OPEN_STATUSES = {"received", "preparing", "ready"}


def board_context(user):
    orders = list(
        Order.objects.select_related("table").prefetch_related("lines").order_by("created_at")
    )
    tables = list(Table.objects.prefetch_related("orders__lines"))
    for table in tables:
        table_orders = list(table.orders.all())
        open_order = next(
            (order for order in table_orders if order.status in OPEN_STATUSES),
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
    return {
        "columns": columns,
        "tables": tables,
        "table_counts": table_counts,
        "active_count": sum(len(column["orders"]) for column in columns if not column["history"]),
        "status_choices": [(status.value, status.label) for status in OVERVIEW_STATUSES],
        "floor_line": floor_line(tables, orders),
        "day_report": day_report(todays_orders, tables),
        "readonly": not can_change_board(user),
    }


def change_order_status(order_id, status):
    if status not in Order.Status.values:
        raise BoardError("Choose a column on the board.")
    order = _order(order_id)
    if status == Order.Status.CANCELLED and order.status != Order.Status.RECEIVED:
        raise BoardError("Only a received order can be cancelled.")
    order.status = status
    order.save(update_fields=["status"])
    return {"status": order.status, "label": order.get_status_display()}


def mark_paid(order_id):
    order = _order(order_id)
    order.paid = True
    order.save(update_fields=["paid"])
    table = order.table
    table.status = Table.Status.NEEDS_CLEANING
    table.needs_payment = False
    table.ordering_key = ""
    table.save(update_fields=["status", "needs_payment", "ordering_key"])
    return {"paid": True}


def change_table_status(number, status):
    if status not in Table.Status.values:
        raise BoardError("Choose a status for the table.")
    table = _table(number)
    table.status = status
    fields = ["status"]
    if status in {Table.Status.READY, Table.Status.NEEDS_CLEANING}:
        table.ordering_key = ""
        fields.append("ordering_key")
    table.save(update_fields=fields)
    return {"status": table.status, "label": table.get_status_display()}


def clear_waiter(number):
    table = _table(number)
    table.needs_waiter = False
    table.save(update_fields=["needs_waiter"])


def clear_payment(number):
    table = _table(number)
    table.needs_payment = False
    table.save(update_fields=["needs_payment"])


def tables_for_codes():
    return list(Table.objects.all())


def replace_table_codes():
    for table in Table.objects.all():
        table.token = new_token()
        table.ordering_key = ""
        table.save(update_fields=["token", "ordering_key"])


def _order(order_id):
    try:
        return Order.objects.select_related("table").get(id=order_id)
    except Order.DoesNotExist:
        raise LookupError


def _table(number):
    try:
        return Table.objects.get(number=number)
    except Table.DoesNotExist:
        raise LookupError
