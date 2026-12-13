from django.db import migrations, models

from apps.menu.seed import apply_diet


class Migration(migrations.Migration):
    dependencies = [
        ("menu", "0004_sharing_photos"),
    ]

    operations = [
        migrations.AddField(
            model_name="menuitem",
            name="vegetarian",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="menuitem",
            name="spicy",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="menuitem",
            name="shrimp_paste",
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name="menuitem",
            name="nuts",
            field=models.BooleanField(default=False),
        ),
        migrations.RunPython(apply_diet, migrations.RunPython.noop),
    ]
