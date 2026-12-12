from django.db import migrations, models


def move_paid_onto_the_order(apps, schema_editor):
    Table = apps.get_model("tables", "Table")
    Order = apps.get_model("orders", "Order")
    for table in Table.objects.filter(status="paid"):
        order = Order.objects.filter(table_id=table.pk).order_by("-created_at").first()
        if order is not None:
            order.paid = True
            order.save(update_fields=["paid"])
        table.status = "order_placed"
        table.needs_payment = False
        table.save(update_fields=["status", "needs_payment"])


class Migration(migrations.Migration):

    dependencies = [
        ("tables", "0008_table_ordering_key"),
        ("orders", "0002_order_paid"),
    ]

    operations = [
        migrations.RunPython(move_paid_onto_the_order, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="table",
            name="status",
            field=models.CharField(
                choices=[
                    ("ready", "Table ready"),
                    ("occupied", "Occupied"),
                    ("order_placed", "Order placed"),
                    ("needs_cleaning", "Needs cleaning"),
                ],
                default="ready",
                max_length=20,
            ),
        ),
    ]
