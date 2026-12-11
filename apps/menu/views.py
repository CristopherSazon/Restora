from django.shortcuts import render

from apps.menu.catalog import categories, menu_items


def home(request):
    return render(
        request,
        "menu/home.html",
        {
            "categories": categories(),
            "items": menu_items(),
        },
    )
