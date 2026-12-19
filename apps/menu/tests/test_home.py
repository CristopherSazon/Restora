import json

from django.test import Client, TestCase

from apps.menu.models import MenuItem
from apps.orders.models import Order
from apps.tables.models import Table


def _scan(client, number):
    token = Table.objects.get(number=number).token
    return client.get(f"/t/{token}/")


class HomePageTests(TestCase):
    def test_home_shows_the_menu_and_an_empty_order(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        self.assertIn("<title>Resto | A little goodness, all day</title>", body)
        self.assertNotIn("Restora", body)
        self.assertIn("Good food,", body)
        self.assertIn("good mood.", body)
        self.assertIn("No table detected", body)
        self.assertNotIn("Call waiter", body)
        self.assertIn("Scan your table", body)
        self.assertIn("Ai Server", body)
        self.assertIn("I can answer questions about the menu", body)
        self.assertIn("On a budget? Let me order for you", body)
        self.assertIn("Finish this order", body)
        self.assertIn('data-can-add="false"', body)
        self.assertIn("All items", body)
        self.assertIn("Drinks", body)
        self.assertIn("BESTSELLER", body)
        self.assertIn("$14.00", body)
        self.assertIn("$13.50", body)
        self.assertIn("$4.75", body)
        self.assertIn("Smashed avocado, poached eggs, chili flakes &amp; sourdough.", body)
        self.assertIn("Open your order, 0 items", body)
        self.assertIn("Ordering unavailable", body)
        self.assertIn("menu/cafe-table.png", body)
        self.assertNotIn("restora-orpin.vercel.app", body)
        for name in (
            "Avocado Toast",
            "Berry Pancakes",
            "Breakfast Bun",
            "Cafe Latte",
            "Flat White",
            "Maple Pancakes",
            "Chicken Avocado Sandwich",
            "Mediterranean Grain Bowl",
            "Tomato Mozzarella Panini",
            "Chicken Caesar Salad",
            "Mushroom Swiss Burger",
            "Salmon Grain Bowl",
            "Roasted Vegetable Wrap",
            "Tomato Soup &amp; Grilled Cheese",
            "Pesto Pasta",
            "Falafel Salad",
        ):
            self.assertIn(name, body)

    def test_a_table_number_in_the_url_does_not_open_the_table(self):
        response = self.client.get("/?table=12")
        body = response.content.decode()

        self.assertIn("No table detected", body)
        self.assertIn("Try demo", body)
        self.assertIn('href="/demo/"', body)
        self.assertNotIn("You're at table 12", body)
        self.assertNotIn("Place order", body)
        self.assertNotIn("Call waiter", body)

    def test_scanning_a_table_code_can_place_an_order(self):
        opened = _scan(self.client, 12)
        self.assertRedirects(opened, "/")
        body = self.client.get("/").content.decode()

        self.assertIn("You're at table 12", body)
        self.assertIn("Ordering for table 12", body)
        self.assertIn("Place order", body)
        self.assertIn('data-can-add="true"', body)
        self.assertIn("Call waiter", body)
        self.assertIn("Scan menu", body)
        self.assertIn(f"/t/{Table.objects.get(number=12).token}/", body)
        self.assertNotIn("Pay now", body)
        self.assertNotIn("No table detected", body)
        self.assertEqual(Table.objects.get(number=12).status, Table.Status.OCCUPIED)

    def test_try_demo_opens_a_table_that_can_take_an_order(self):
        Table.objects.exclude(number=7).update(status=Table.Status.ORDER_PLACED)

        opened = self.client.get("/demo/")
        self.assertRedirects(opened, "/")
        body = self.client.get("/").content.decode()

        self.assertIn("You're at table 7", body)
        self.assertIn("Place order", body)
        self.assertNotIn("No table detected", body)
        self.assertEqual(Table.objects.get(number=7).status, Table.Status.OCCUPIED)

    def test_only_the_first_guest_can_add_and_place_an_order(self):
        _scan(self.client, 5)
        other = Client()
        _scan(other, 5)

        first = self.client.get("/").content.decode()
        second = other.get("/").content.decode()

        self.assertIn("Place order", first)
        self.assertIn('aria-label="Add Cafe Latte to your order"', first)
        self.assertIn("You're at table 5", second)
        self.assertIn("Cafe Latte", second)
        self.assertIn("Scan menu", second)
        self.assertIn("Someone else is ordering for this table.", second)
        self.assertIn('data-can-add="false"', second)
        self.assertNotIn("Place order", second)
        self.assertNotIn('class="add"', second)

        latte = MenuItem.objects.get(name="Cafe Latte")
        refused = other.post(
            "/orders/",
            data=json.dumps({"items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )
        self.assertEqual(refused.status_code, 400)
        self.assertFalse(Order.objects.exists())

        staff = Client()
        staff.login(username="staff", password="restora")
        released = staff.post("/staff/tables/5/", {"status": "ready"})
        self.assertEqual(released.status_code, 200)
        self.assertIn("Place order", other.get("/").content.decode())
        self.assertNotIn("Place order", self.client.get("/").content.decode())

    def test_a_guest_can_call_a_waiter_for_the_table(self):
        refused = self.client.post("/tables/12/waiter/")
        self.assertEqual(refused.status_code, 400)
        self.assertFalse(Table.objects.get(number=12).needs_waiter)

        _scan(self.client, 12)
        response = self.client.post("/tables/12/waiter/")
        table = Table.objects.get(number=12)

        self.assertRedirects(response, "/")
        self.assertTrue(table.needs_waiter)
        self.assertContains(self.client.get("/"), "Waiter called")

    def test_ready_for_payment_shows_only_after_an_order_is_placed(self):
        _scan(self.client, 12)
        hidden = self.client.get("/")
        self.assertNotIn("Pay now", hidden.content.decode())

        refused = self.client.post("/tables/12/payment/")
        self.assertEqual(refused.status_code, 400)
        self.assertFalse(Table.objects.get(number=12).needs_payment)

        Table.objects.filter(number=12).update(status=Table.Status.ORDER_PLACED)
        shown = self.client.get("/")
        self.assertContains(shown, "Call waiter")
        self.assertContains(shown, "Pay now")

        response = self.client.post("/tables/12/payment/")
        self.assertRedirects(response, "/")
        self.assertTrue(Table.objects.get(number=12).needs_payment)
        self.assertContains(self.client.get("/"), "Payment requested")

        Order.objects.create(table=Table.objects.get(number=12), paid=True)
        Table.objects.filter(number=12).update(needs_payment=False)
        settled = self.client.get("/").content.decode()
        self.assertNotIn("Pay now", settled)
        self.assertNotIn("Payment requested", settled)
        self.assertEqual(self.client.post("/tables/12/payment/").status_code, 400)

    def test_staff_can_open_the_menu_but_cannot_place_an_order(self):
        self.client.login(username="staff", password="restora")
        _scan(self.client, 12)

        response = self.client.get("/")
        body = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn("You're at table 12", body)
        self.assertIn("Good food,", body)
        self.assertIn("Staff can browse the menu.", body)
        self.assertIn("Ordering unavailable", body)
        self.assertIn('href="/staff/"', body)
        self.assertNotIn("Place order", body)
        self.assertNotIn("Call waiter", body)
