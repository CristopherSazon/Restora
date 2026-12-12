from django.contrib import admin

from apps.tables.models import Table


@admin.register(Table)
class TableAdmin(admin.ModelAdmin):
    list_display = ("number", "status", "needs_waiter", "needs_payment")
    list_filter = ("status",)
