from apps.orders.models import Order
from apps.tables.models import Table


def floor_line(tables, orders):
    parts = []
    for table in tables:
        if table.needs_waiter:
            parts.append(f"Table {table.number} needs a waiter.")
    for table in tables:
        if table.needs_payment:
            parts.append(f"Table {table.number} is ready for payment.")
    for table in tables:
        if table.status == Table.Status.NEEDS_CLEANING:
            parts.append(f"Table {table.number} needs cleaning.")
    received = sum(order.status == Order.Status.RECEIVED for order in orders)
    if received == 1:
        parts.append("One order is still received.")
    elif received:
        parts.append(f"{received} orders are still received.")
    if not parts:
        return "The floor is clear."
    return " ".join(parts)


def kitchen_note(order, items_by_name):
    bits = []
    side = False
    pasted = False
    for line in order.lines.all():
        bits.append(f"{line.quantity} {line.name}")
        item = items_by_name.get(line.name)
        if item is not None and item.shrimp_paste:
            if "on the side" in item.description.lower():
                side = True
            else:
                pasted = True
    note = ". ".join(bits) + "."
    if side:
        note += " Shrimp paste on the side."
    if pasted:
        note += " Has shrimp paste."
    return note


def day_report(orders, tables):
    sold = {}
    cancelled = 0
    unpaid = 0
    for order in orders:
        if order.status == Order.Status.CANCELLED:
            cancelled += 1
            continue
        if not order.paid:
            unpaid += 1
        if order.status != Order.Status.COMPLETED:
            continue
        for line in order.lines.all():
            sold[line.name] = sold.get(line.name, 0) + line.quantity
    cleaning = [
        table.number
        for table in tables
        if table.status == Table.Status.NEEDS_CLEANING
    ]
    return " ".join((
        f"Today: {_sold(sold)}.",
        _count(cancelled, "order cancelled", "orders cancelled", "No orders cancelled."),
        _count(unpaid, "order still unpaid", "orders still unpaid", "No orders unpaid."),
        _cleaning(cleaning),
    ))


def _sold(sold):
    if not sold:
        return "nothing sold"
    parts = [f"{sold[name]} {name}" for name in sorted(sold)]
    if len(parts) == 1:
        body = parts[0]
    elif len(parts) == 2:
        body = f"{parts[0]} and {parts[1]}"
    else:
        body = ", ".join(parts[:-1]) + f", and {parts[-1]}"
    return f"{body} sold"


def _count(amount, one, many, empty):
    if amount == 0:
        return empty
    if amount == 1:
        return f"1 {one}."
    return f"{amount} {many}."


def _cleaning(numbers):
    if not numbers:
        return "No table needs cleaning."
    if len(numbers) == 1:
        return f"Table {numbers[0]} needs cleaning."
    if len(numbers) == 2:
        return f"Tables {numbers[0]} and {numbers[1]} need cleaning."
    listed = ", ".join(str(number) for number in numbers[:-1])
    return f"Tables {listed}, and {numbers[-1]} need cleaning."
