from django.urls import path

from apps.tables.views import call_waiter

urlpatterns = [
    path("tables/<int:number>/waiter/", call_waiter, name="call-waiter"),
]
