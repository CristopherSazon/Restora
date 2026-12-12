from django.urls import path

from apps.tables.views import call_waiter, request_payment

urlpatterns = [
    path("tables/<int:number>/waiter/", call_waiter, name="call-waiter"),
    path("tables/<int:number>/payment/", request_payment, name="request-payment"),
]
