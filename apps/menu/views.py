import json

from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.menu.services import AIError, answer_guest, home_context, open_demo_table


def home(request):
    context = home_context(request)
    table = context["table"]
    context["scan_url"] = (
        request.build_absolute_uri(reverse("scan-table", args=[table.token])) if table else ""
    )
    return render(request, "menu/home.html", context)


@require_POST
def ask_menu(request):
    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"error": "Ask about the menu."}, status=400)
    if not isinstance(payload, dict):
        return JsonResponse({"error": "Ask about the menu."}, status=400)
    try:
        result = answer_guest(request, payload)
    except AIError as error:
        return JsonResponse({"error": error.message}, status=400)
    return JsonResponse(result)


def try_demo(request):
    open_demo_table(request)
    return redirect("home")
