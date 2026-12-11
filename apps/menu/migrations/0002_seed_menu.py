from django.db import migrations

from apps.menu.seed import load_menu


class Migration(migrations.Migration):
    dependencies = [
        ("menu", "0001_initial_menu"),
    ]

    operations = [
        migrations.RunPython(load_menu, migrations.RunPython.noop),
    ]
