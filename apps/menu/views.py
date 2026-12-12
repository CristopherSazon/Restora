import random

from django.shortcuts import redirect, render

from apps.menu.catalog import categories, menu_items
from apps.tables.access import remember_table, table_from_session
from apps.tables.models import Table

ACCEPTING = {Table.Status.READY, Table.Status.OCCUPIED}


def home(request):
    table = table_from_session(request)
    submitted_order = table.submitted_order() if table is not None else None
    staff = request.user.is_authenticated and request.user.is_staff
    return render(
        request,
        "menu/home.html",
        {
            "categories": categories(),
            "items": menu_items(),
            "table": table,
            "submitted_order": submitted_order,
            "staff": staff,
            "can_place": (
                not staff
                and table is not None
                and submitted_order is None
                and table.status in ACCEPTING
            ),
        },
    )


def try_demo(request):
    candidates = [
        table
        for table in Table.objects.all()
        if table.status in ACCEPTING and table.submitted_order() is None
    ]
    if candidates:
        remember_table(request, random.choice(candidates))
    return redirect("home")
