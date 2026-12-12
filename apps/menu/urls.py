from django.urls import path

from apps.menu.views import ask_menu, home, try_demo

urlpatterns = [
    path("", home, name="home"),
    path("menu/ask/", ask_menu, name="menu-ask"),
    path("demo/", try_demo, name="try-demo"),
]
