from django.shortcuts import render

from apps.menu.catalog import categories, menu_items
from apps.tables.models import Table

ACCEPTING = {Table.Status.READY, Table.Status.OCCUPIED}


def home(request):
    table = _table(request.GET.get("table"))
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


def _table(raw):
    if raw is None or not str(raw).isdigit():
        return None
    return Table.objects.filter(number=int(raw)).first()
