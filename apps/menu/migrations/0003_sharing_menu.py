from django.db import migrations, models

from apps.menu.seed import load_sharing


class Migration(migrations.Migration):
    dependencies = [
        ("menu", "0002_seed_menu"),
    ]

    operations = [
        migrations.AddField(
            model_name="menuitem",
            name="serves",
            field=models.PositiveSmallIntegerField(default=1),
        ),
        migrations.RunPython(load_sharing, migrations.RunPython.noop),
    ]
