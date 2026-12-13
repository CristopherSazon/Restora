from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.orders.services import PlaceOrderError, order_for_page, order_note, place_for_guest


@require_POST
def place(request):
    try:
        order = place_for_guest(request, request.body)
    except PlaceOrderError as error:
        return JsonResponse({"error": error.message}, status=400)
    return JsonResponse({"url": reverse("order", args=[order.id])}, status=201)


def order_page(request, order_id):
    order = order_for_page(order_id)
    if order is None:
        return render(request, "orders/unavailable.html", status=404)
    return render(
        request,
        "orders/order.html",
        {"order": order, "note": order_note(order)},
    )
