from django.db import migrations

from apps.staff.seed import load_staff


class Migration(migrations.Migration):
    dependencies = [
        ("auth", "0012_alter_user_first_name_max_length"),
    ]

    operations = [
        migrations.RunPython(load_staff, migrations.RunPython.noop),
    ]
