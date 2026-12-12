from django.db import models


class MenuCategory(models.Model):
    name = models.CharField(max_length=40, unique=True)
    position = models.PositiveSmallIntegerField()

    class Meta:
        ordering = ["position"]

    def __str__(self):
        return self.name


class MenuItem(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    category = models.ForeignKey(
        MenuCategory,
        related_name="menu_items",
        on_delete=models.CASCADE,
    )
    badge = models.CharField(max_length=40, blank=True)
    display_order = models.PositiveSmallIntegerField()
    photo = models.CharField(max_length=120)
    serves = models.PositiveSmallIntegerField(default=1)

    class Meta:
        ordering = ["display_order"]

    def __str__(self):
        return self.name
