from django.urls import path

from apps.orders.views import order_page, place

urlpatterns = [
    path("orders/", place, name="place-order"),
    path("order/<uuid:order_id>/", order_page, name="order"),
]
