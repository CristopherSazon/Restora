import secrets

from django.db import migrations, models


def new_token():
    return secrets.token_urlsafe(16)


def fill_tokens(apps, schema_editor):
    Table = apps.get_model("tables", "Table")
    for table in Table.objects.all():
        table.token = new_token()
        table.save(update_fields=["token"])


class Migration(migrations.Migration):

    dependencies = [
        ("tables", "0006_drop_ready_for_payment_status"),
    ]

    operations = [
        migrations.AddField(
            model_name="table",
            name="token",
            field=models.CharField(max_length=32, null=True),
        ),
        migrations.RunPython(fill_tokens, migrations.RunPython.noop),
        migrations.AlterField(
            model_name="table",
            name="token",
            field=models.CharField(default=new_token, max_length=32, unique=True),
        ),
    ]
