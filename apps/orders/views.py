from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse
from django.views.decorators.http import require_POST

from apps.orders.models import Order
from apps.orders.services import PlaceOrderError, place_order, read_payload

STATUS_NOTE = {
    Order.Status.RECEIVED: (
        "Your order has been saved. Kitchen notifications are not connected yet, "
        "so please let a staff member know."
    ),
}


@require_POST
def place(request):
    if request.user.is_authenticated and request.user.is_staff:
        return JsonResponse({"error": "Staff cannot place an order."}, status=400)
    try:
        table_number, items = read_payload(request.body)
        order = place_order(table_number, items)
    except PlaceOrderError as error:
        return JsonResponse({"error": error.message}, status=400)
    return JsonResponse({"url": reverse("order", args=[order.id])}, status=201)


def order_page(request, order_id):
    order = (
        Order.objects.filter(id=order_id)
        .select_related("table")
        .prefetch_related("lines")
        .first()
    )
    if order is None:
        return render(request, "orders/unavailable.html", status=404)
    note = STATUS_NOTE.get(
        order.status,
        "This page checks for status updates automatically.",
    )
    return render(
        request,
        "orders/order.html",
        {"order": order, "note": note},
    )
