from django.urls import path

from apps.menu.views import home, try_demo

urlpatterns = [
    path("", home, name="home"),
    path("demo/", try_demo, name="try-demo"),
]
