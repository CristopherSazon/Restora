import secrets

from django.db import models


def new_token():
    return secrets.token_urlsafe(16)


class Table(models.Model):
    class Status(models.TextChoices):
        READY = "ready", "Table ready"
        OCCUPIED = "occupied", "Occupied"
        ORDER_PLACED = "order_placed", "Order placed"
        PAID = "paid", "Paid"
        NEEDS_CLEANING = "needs_cleaning", "Needs cleaning"

    number = models.PositiveSmallIntegerField(unique=True)
    token = models.CharField(max_length=32, unique=True, default=new_token)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.READY,
    )
    needs_waiter = models.BooleanField(default=False)
    needs_payment = models.BooleanField(default=False)
    ordering_key = models.CharField(max_length=40, blank=True, default="")

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Table {self.number}"

    def submitted_order(self):
        return self.orders.filter(status__in=("received", "preparing", "ready")).first()
