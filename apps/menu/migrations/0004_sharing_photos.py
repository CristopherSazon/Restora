from django.db import migrations

from apps.menu.seed import SHARING


def set_photos(apps, schema_editor):
    MenuItem = apps.get_model("menu", "MenuItem")
    for _order, _price, _serves, name, _description, photo in SHARING:
        MenuItem.objects.filter(name=name).update(photo=photo)


class Migration(migrations.Migration):
    dependencies = [
        ("menu", "0003_sharing_menu"),
    ]

    operations = [
        migrations.RunPython(set_photos, migrations.RunPython.noop),
    ]
