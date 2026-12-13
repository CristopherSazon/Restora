from django.db import migrations

from apps.staff.seed import load_reviewer


class Migration(migrations.Migration):
    dependencies = [
        ("staff", "0001_seed_staff"),
    ]

    operations = [
        migrations.RunPython(load_reviewer, migrations.RunPython.noop),
    ]
