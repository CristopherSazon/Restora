import json
from decimal import Decimal

from django.test import TestCase

from apps.menu.models import MenuItem
from apps.orders.models import Order
from apps.tables.models import Table


class PlaceOrderTests(TestCase):
    def test_a_table_number_cannot_place_an_order(self):
        latte = MenuItem.objects.get(name="Cafe Latte")
        response = self.client.post(
            "/orders/",
            data=json.dumps({"table": 12, "items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("QR", response.json()["error"])
        self.assertFalse(Order.objects.exists())

    def test_placing_an_order_saves_it_for_the_scanned_table(self):
        latte = MenuItem.objects.get(name="Cafe Latte")
        _scan(self.client, 12)
        response = self.client.post(
            "/orders/",
            data=json.dumps({"table": 4, "items": [{"id": latte.id, "quantity": 2}]}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 201)
        order = Order.objects.get()
        table = Table.objects.get(number=12)
        self.assertEqual(order.status, Order.Status.RECEIVED)
        self.assertEqual(order.table, table)
        self.assertEqual(table.status, Table.Status.ORDER_PLACED)
        line = order.lines.get()
        self.assertEqual(line.name, "Cafe Latte")
        self.assertEqual(line.quantity, 2)
        self.assertEqual(line.unit_price, Decimal("5.00"))
        self.assertEqual(order.subtotal, Decimal("10.00"))

        page = self.client.get(response.json()["url"])
        body = page.content.decode()
        self.assertEqual(page.status_code, 200)
        self.assertIn("Your order is saved.", body)
        self.assertIn(f"Order #{order.public_number}", body)
        self.assertIn("Table 12", body)
        self.assertIn("Order received", body)
        self.assertIn("2 ×", body)
        self.assertIn("Cafe Latte", body)
        self.assertIn("$10.00", body)
        self.assertIn("Kitchen notifications are not connected yet", body)

    def test_a_table_still_knows_the_order_after_it_is_submitted(self):
        latte = MenuItem.objects.get(name="Cafe Latte")
        _scan(self.client, 12)
        self.client.post(
            "/orders/",
            data=json.dumps({"table": 12, "items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )
        order = Order.objects.get()
        table = Table.objects.get(number=12)

        self.assertEqual(table.submitted_order(), order)
        order.status = Order.Status.PREPARING
        order.save()
        self.assertEqual(Table.objects.get(number=12).submitted_order(), order)

        again = self.client.post(
            "/orders/",
            data=json.dumps({"table": 12, "items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )
        self.assertEqual(again.status_code, 400)
        self.assertEqual(Order.objects.count(), 1)
        self.assertIn(order.public_number, again.json()["error"])

        home = self.client.get("/")
        body = home.content.decode()
        self.assertIn(f"Order #{order.public_number}", body)
        self.assertIn("Preparing", body)
        self.assertIn(f"/order/{order.id}/", body)
        self.assertIn("View your order", body)
        self.assertNotIn(">Place order<", body)

    def test_a_table_that_already_ordered_cannot_place_another(self):
        table = Table.objects.get(number=4)
        table.status = Table.Status.ORDER_PLACED
        table.save()
        latte = MenuItem.objects.get(name="Cafe Latte")
        _scan(self.client, 4)

        response = self.client.post(
            "/orders/",
            data=json.dumps({"table": 4, "items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(Order.objects.exists())
        table.refresh_from_db()
        self.assertEqual(table.status, Table.Status.ORDER_PLACED)

    def test_unknown_order_page_says_unavailable(self):
        response = self.client.get("/order/997b25b3-40d2-47ae-aeb1-daa9d60b4aa4/")
        self.assertEqual(response.status_code, 404)
        self.assertIn("Order unavailable", response.content.decode())


def _scan(client, number):
    token = Table.objects.get(number=number).token
    client.get(f"/t/{token}/")
