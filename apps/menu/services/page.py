import random

from apps.ai.services.llm_service import AIError
from apps.menu.ai.order_assistant import answer
from apps.menu.dtos import categories, menu_items
from apps.tables.models import Table
from apps.tables.services.access import ACCEPTING, guest_can_order, remember_table, table_from_session


def home_context(request):
    table = table_from_session(request)
    submitted_order = table.submitted_order() if table is not None else None
    latest_order = table.orders.first() if table is not None else None
    staff = request.user.is_authenticated and request.user.is_staff
    can_place = table is not None and guest_can_order(request, table)
    return {
        "categories": categories(),
        "items": menu_items(),
        "table": table,
        "submitted_order": submitted_order,
        "order_paid": latest_order.paid if latest_order is not None else False,
        "staff": staff,
        "can_place": can_place,
        "view_only": (
            table is not None
            and not staff
            and submitted_order is None
            and not can_place
            and table.status in ACCEPTING
        ),
    }


def answer_guest(request, payload):
    table = table_from_session(request)
    can_add = table is not None and guest_can_order(request, table)
    return answer(
        payload.get("message"),
        payload.get("added"),
        can_add,
        payload.get("history"),
        payload.get("order"),
    )


def open_demo_table(request):
    open_tables = [
        table
        for table in Table.objects.all()
        if table.status in ACCEPTING and table.submitted_order() is None
    ]
    free = [table for table in open_tables if not table.ordering_key]
    candidates = free or open_tables
    if candidates:
        remember_table(request, random.choice(candidates))


__all__ = ["AIError", "answer_guest", "home_context", "open_demo_table"]
