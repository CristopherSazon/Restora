from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("tables", "0007_table_token"),
    ]

    operations = [
        migrations.AddField(
            model_name="table",
            name="ordering_key",
            field=models.CharField(blank=True, default="", max_length=40),
        ),
    ]
