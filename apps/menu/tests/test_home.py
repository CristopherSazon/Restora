from django.test import TestCase

from apps.tables.models import Table


class HomePageTests(TestCase):
    def test_home_shows_the_menu_and_an_empty_order(self):
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        body = response.content.decode()
        self.assertIn("Good food,", body)
        self.assertIn("good mood.", body)
        self.assertIn("No table detected", body)
        self.assertNotIn("Call waiter", body)
        self.assertIn("Scan your table", body)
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

    def test_a_ready_table_can_place_an_order(self):
        response = self.client.get("/?table=12")
        body = response.content.decode()

        self.assertIn("You're at table 12", body)
        self.assertIn("Ordering for table 12", body)
        self.assertIn("Place order", body)
        self.assertIn("Call waiter", body)
        self.assertNotIn("No table detected", body)

    def test_a_guest_can_call_a_waiter_for_the_table(self):
        response = self.client.post("/tables/12/waiter/")
        table = Table.objects.get(number=12)

        self.assertRedirects(response, "/?table=12")
        self.assertTrue(table.needs_waiter)
        self.assertContains(self.client.get("/?table=12"), "Waiter called")

    def test_staff_can_open_the_menu_but_cannot_place_an_order(self):
        self.client.login(username="staff", password="restora")

        response = self.client.get("/?table=12")
        body = response.content.decode()

        self.assertEqual(response.status_code, 200)
        self.assertIn("You're at table 12", body)
        self.assertIn("Good food,", body)
        self.assertIn("Staff can browse the menu.", body)
        self.assertIn("Ordering unavailable", body)
        self.assertIn('href="/staff/"', body)
        self.assertNotIn("Place order", body)
        self.assertNotIn("Call waiter", body)
