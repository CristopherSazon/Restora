from django.contrib import admin

from apps.orders.models import Order, OrderLine


class OrderLineInline(admin.TabularInline):
    model = OrderLine
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("public_number", "table", "status", "paid", "created_at")
    list_filter = ("status", "paid")
    inlines = [OrderLineInline]
