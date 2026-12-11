from django.urls import path

from apps.menu.views import home

urlpatterns = [
    path("", home, name="home"),
]
