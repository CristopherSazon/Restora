from django.urls import path

from apps.staff.views import board, login_page, logout_page, move_order

urlpatterns = [
    path("staff/login/", login_page, name="staff-login"),
    path("staff/logout/", logout_page, name="staff-logout"),
    path("staff/", board, name="staff-board"),
    path("staff/orders/<uuid:order_id>/", move_order, name="staff-move-order"),
]
