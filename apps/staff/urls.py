from django.urls import path

from apps.staff.views import (
    board,
    clear_payment,
    clear_waiter,
    login_page,
    logout_page,
    mark_order_paid,
    move_order,
    replace_table_codes,
    table_codes,
    update_table,
)

urlpatterns = [
    path("staff/login/", login_page, name="staff-login"),
    path("staff/logout/", logout_page, name="staff-logout"),
    path("staff/", board, name="staff-board"),
    path("staff/orders/<uuid:order_id>/", move_order, name="staff-move-order"),
    path("staff/orders/<uuid:order_id>/paid/", mark_order_paid, name="staff-mark-order-paid"),
    path("staff/tables/codes/", table_codes, name="staff-table-codes"),
    path("staff/tables/codes/replace/", replace_table_codes, name="staff-replace-codes"),
    path("staff/tables/<int:number>/", update_table, name="staff-update-table"),
    path("staff/tables/<int:number>/waiter/", clear_waiter, name="staff-clear-waiter"),
    path("staff/tables/<int:number>/payment/", clear_payment, name="staff-clear-payment"),
]
