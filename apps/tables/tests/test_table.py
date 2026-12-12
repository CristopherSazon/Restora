from django.test import TestCase

from apps.tables.models import Table


class TableStatusTests(TestCase):
    def test_twelve_tables_start_ready(self):
        tables = list(Table.objects.order_by("number"))

        self.assertEqual([table.number for table in tables], list(range(1, 13)))
        self.assertTrue(all(table.status == Table.Status.READY for table in tables))
        tokens = [table.token for table in tables]
        self.assertEqual(len(tokens), len(set(tokens)))
        self.assertTrue(all(tokens))

    def test_a_table_reports_one_status_at_a_time(self):
        table = Table.objects.get(number=12)

        self.assertEqual(table.status, Table.Status.READY)
        for status in (
            Table.Status.OCCUPIED,
            Table.Status.ORDER_PLACED,
            Table.Status.PAID,
            Table.Status.NEEDS_CLEANING,
            Table.Status.READY,
        ):
            table.status = status
            table.save()
            stored = Table.objects.get(number=12)
            self.assertEqual(stored.status, status)
            self.assertEqual(stored.get_status_display(), dict(Table.Status.choices)[status])
