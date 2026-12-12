from django.db import models


class Table(models.Model):
    class Status(models.TextChoices):
        READY = "ready", "Table ready"
        OCCUPIED = "occupied", "Occupied"
        ORDER_PLACED = "order_placed", "Order placed"
        READY_FOR_PAYMENT = "ready_for_payment", "Ready for payment"
        PAID = "paid", "Paid"
        NEEDS_CLEANING = "needs_cleaning", "Needs cleaning"

    number = models.PositiveSmallIntegerField(unique=True)
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.READY,
    )
    needs_waiter = models.BooleanField(default=False)

    class Meta:
        ordering = ["number"]

    def __str__(self):
        return f"Table {self.number}"

    def submitted_order(self):
        return self.orders.filter(status__in=("received", "preparing", "ready")).first()
