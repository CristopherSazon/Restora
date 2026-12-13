import json
import random

from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.ai.services.llm_service import AIError
from apps.menu.ai.order_assistant import answer
from apps.menu.catalog import categories, menu_items
from apps.tables.access import guest_can_order, remember_table, table_from_session
from apps.tables.models import Table

ACCEPTING = {Table.Status.READY, Table.Status.OCCUPIED}


def home(request):
    table = table_from_session(request)
    submitted_order = table.submitted_order() if table is not None else None
    latest_order = table.orders.first() if table is not None else None
    staff = request.user.is_authenticated and request.user.is_staff
    can_place = table is not None and guest_can_order(request, table)
    return render(
        request,
        "menu/home.html",
        {
            "categories": categories(),
            "items": menu_items(),
            "table": table,
            "submitted_order": submitted_order,
            "order_paid": latest_order.paid if latest_order is not None else False,
            "staff": staff,
            "can_place": can_place,
            "view_only": table is not None and not staff and submitted_order is None and not can_place and table.status in ACCEPTING,
            "scan_url": request.build_absolute_uri(reverse("scan-table", args=[table.token])) if table else "",
        },
    )


@require_POST
def ask_menu(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Ask about the menu."}, status=400)
    if not isinstance(payload, dict):
        return JsonResponse({"error": "Ask about the menu."}, status=400)
    table = table_from_session(request)
    can_add = table is not None and guest_can_order(request, table)
    try:
        result = answer(
            payload.get("message"),
            payload.get("added"),
            can_add,
            payload.get("history"),
            payload.get("order"),
        )
    except AIError as error:
        return JsonResponse({"error": error.message}, status=400)
    return JsonResponse(result)


def try_demo(request):
    open_tables = [
        table
        for table in Table.objects.all()
        if table.status in ACCEPTING and table.submitted_order() is None
    ]
    free = [table for table in open_tables if not table.ordering_key]
    candidates = free or open_tables
    if candidates:
        remember_table(request, random.choice(candidates))
    return redirect("home")
