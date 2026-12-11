import json

from django.db import transaction

from apps.menu.models import MenuItem
from apps.orders.models import Order, OrderLine
from apps.tables.models import Table

ACCEPTING = {Table.Status.READY, Table.Status.OCCUPIED}


class PlaceOrderError(Exception):
    def __init__(self, message):
        self.message = message


@transaction.atomic
def place_order(table_number, items):
    table = Table.objects.select_for_update().filter(number=table_number).first()
    if table is None:
        raise PlaceOrderError("That table was not found.")
    existing = table.submitted_order()
    if existing is not None:
        raise PlaceOrderError(
            f"Table {table.number} already has order {existing.public_number}."
        )
    if table.status not in ACCEPTING:
        raise PlaceOrderError(f"Table {table.number} is {table.get_status_display().lower()}.")

    quantities = _quantities(items)
    menu_items = {item.id: item for item in MenuItem.objects.filter(id__in=quantities)}
    if set(quantities) != set(menu_items):
        raise PlaceOrderError("One of those menu items is no longer available.")

    order = Order.objects.create(table=table, status=Order.Status.RECEIVED)
    OrderLine.objects.bulk_create(
        OrderLine(
            order=order,
            name=menu_items[item_id].name,
            quantity=quantity,
            unit_price=menu_items[item_id].price,
        )
        for item_id, quantity in quantities.items()
    )
    table.status = Table.Status.ORDER_PLACED
    table.save(update_fields=["status"])
    return order


def _quantities(items):
    if not isinstance(items, list) or not items:
        raise PlaceOrderError("Add at least one item before placing the order.")
    quantities = {}
    for item in items:
        try:
            item_id = int(item["id"])
            quantity = int(item["quantity"])
        except (KeyError, TypeError, ValueError):
            raise PlaceOrderError("Each item needs an id and a quantity.")
        if quantity < 1:
            continue
        quantities[item_id] = quantities.get(item_id, 0) + quantity
    if not quantities:
        raise PlaceOrderError("Add at least one item before placing the order.")
    return quantities


def read_payload(raw):
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        raise PlaceOrderError("Send the order as JSON.")
    try:
        table_number = int(payload["table"])
    except (KeyError, TypeError, ValueError):
        raise PlaceOrderError("Choose a table before placing the order.")
    return table_number, payload.get("items")
