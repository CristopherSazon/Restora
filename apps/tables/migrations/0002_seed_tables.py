from django.db import migrations

from apps.tables.seed import load_tables


class Migration(migrations.Migration):
    dependencies = [
        ("tables", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(load_tables, migrations.RunPython.noop),
    ]
