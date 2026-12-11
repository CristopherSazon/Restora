def load_tables(apps, schema_editor):
    Table = apps.get_model("tables", "Table")
    Table.objects.bulk_create(
        Table(number=number, status="ready")
        for number in range(1, 13)
    )
