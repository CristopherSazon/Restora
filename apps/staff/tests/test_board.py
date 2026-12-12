import json
import re
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import Client, TestCase

from apps.menu.models import MenuItem
from apps.orders.models import Order, OrderLine
from apps.tables.models import Table


class StaffBoardTests(TestCase):
    def test_a_guest_is_sent_to_the_staff_login(self):
        response = self.client.get("/staff/")
        self.assertRedirects(response, "/staff/login/?next=/staff/")

        page = self.client.get("/staff/login/")
        self.assertContains(page, "Welcome back")
        self.assertContains(page, "Your place for keeping the kitchen moving.")

    def test_a_wrong_password_stays_on_the_login_page(self):
        response = self.client.post(
            "/staff/login/",
            {"username": "staff", "password": "nope"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "That sign-in was not recognized.")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_staff_sees_every_table_in_number_order(self):
        self.client.login(username="staff", password="restora")

        response = self.client.get("/staff/")
        tables = _tables_region(response.content.decode())

        self.assertEqual(
            [f"{number} Table ready" for number in range(1, 13)],
            tables,
        )

    def test_staff_sees_each_table_status(self):
        Table.objects.filter(number=2).update(status=Table.Status.OCCUPIED)
        Table.objects.filter(number=4).update(status=Table.Status.ORDER_PLACED)
        preparing = _order(4)
        preparing.status = Order.Status.PREPARING
        preparing.save(update_fields=["status"])
        served = _order(8)
        served.status = Order.Status.COMPLETED
        served.paid = True
        served.save(update_fields=["status", "paid"])
        done = _order(6)
        done.status = Order.Status.COMPLETED
        done.save(update_fields=["status"])
        Table.objects.filter(number=10).update(status=Table.Status.NEEDS_CLEANING)
        self.client.login(username="staff", password="restora")

        body = self.client.get("/staff/").content.decode()
        tables = _tables_region(body)
        overview = _tables_html(body)

        self.assertEqual("2 Occupied", tables[1])
        self.assertEqual("4 Occupied", tables[3])
        self.assertEqual("6 Table ready", tables[5])
        self.assertEqual("8 Table ready", tables[7])
        self.assertEqual("10 Needs cleaning", tables[9])
        self.assertEqual("1 Table ready", tables[0])
        self.assertIn("Order preparing", _table_article(overview, 4))
        self.assertIn("Order served", _table_article(overview, 6))
        paid_table = _table_article(overview, 8)
        self.assertNotIn("Order paid", paid_table)
        self.assertNotIn("Order served", paid_table)
        self.assertNotIn(">Paid<", paid_table)
        self.assertIn("Paid", _ticket(body, served.public_number))
        self.assertNotIn("Order placed", overview)
        self.assertNotIn('value="paid"', overview)

    def test_a_missing_table_is_left_out_of_the_list(self):
        Table.objects.get(number=7).delete()
        self.client.login(username="staff", password="restora")

        numbers = [
            item.split(" ", 1)[0]
            for item in _tables_region(self.client.get("/staff/").content.decode())
        ]

        self.assertEqual([str(number) for number in range(1, 13) if number != 7], numbers)

    def test_the_table_list_shows_the_table_and_not_its_order(self):
        order = _order(table=3)
        Table.objects.filter(number=3).update(status=Table.Status.ORDER_PLACED)
        self.client.login(username="staff", password="restora")

        body = self.client.get("/staff/").content.decode()
        region = _tables_html(body)
        article = _table_article(region, 3)

        self.assertIn(order.public_number, body)
        self.assertNotIn(order.public_number, article)
        self.assertNotIn("<form", article)
        self.assertNotIn("<button", article)
        self.assertNotIn("href=", article)
        self.assertEqual("3 Occupied", _tables_region(body)[2])
        self.assertIn("Order received", article)

    def test_moving_an_order_leaves_the_table_status(self):
        order = _order(table=5)
        Table.objects.filter(number=5).update(status=Table.Status.ORDER_PLACED)
        self.client.login(username="staff", password="restora")

        moved = self.client.post(
            f"/staff/orders/{order.id}/",
            {"status": Order.Status.PREPARING},
        )
        body = self.client.get("/staff/").content.decode()
        tables = _tables_region(body)

        self.assertEqual(moved.status_code, 200)
        self.assertEqual(Table.objects.get(number=5).status, Table.Status.ORDER_PLACED)
        self.assertEqual("5 Occupied", tables[4])
        self.assertIn("Order preparing", _table_article(_tables_html(body), 5))

    def test_staff_can_mark_a_table_needs_cleaning(self):
        self.client.login(username="staff", password="restora")

        response = self.client.post("/staff/tables/4/", {"status": "needs_cleaning"})
        table = Table.objects.get(number=4)
        shown = _tables_region(self.client.get("/staff/").content.decode())

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["label"], "Needs cleaning")
        self.assertEqual(table.status, Table.Status.NEEDS_CLEANING)
        self.assertEqual("4 Needs cleaning", shown[3])

    def test_a_called_waiter_shows_on_the_table(self):
        Table.objects.filter(number=9).update(needs_waiter=True)
        self.client.login(username="staff", password="restora")

        response = self.client.get("/staff/")
        body = response.content.decode()

        self.assertIn("Needs waiter", body)
        cleared = self.client.post("/staff/tables/9/waiter/")
        self.assertRedirects(cleared, "/staff/")
        self.assertFalse(Table.objects.get(number=9).needs_waiter)
        self.assertNotIn("Needs waiter", self.client.get("/staff/").content.decode())

    def test_a_payment_request_shows_on_the_table(self):
        Table.objects.filter(number=4).update(
            status=Table.Status.ORDER_PLACED,
            needs_payment=True,
        )
        self.client.login(username="staff", password="restora")

        order = _order(4)
        body = self.client.get("/staff/").content.decode()
        self.assertIn("For payment", body)
        self.assertIn("Show", body)
        self.assertIn(f"Order #{order.public_number}", body)
        self.assertIn("2 ×", body)
        self.assertIn("Cafe Latte", body)
        self.assertIn("$10.00", body)
        self.assertIn("Paid", body)
        self.assertNotIn("Ready for payment", body)
        self.assertNotIn("ready_for_payment", body)

        paid = self.client.post(f"/staff/orders/{order.id}/paid/")
        self.assertEqual(paid.status_code, 200)
        order.refresh_from_db()
        table = Table.objects.get(number=4)
        self.assertTrue(order.paid)
        self.assertEqual(table.status, Table.Status.NEEDS_CLEANING)
        self.assertFalse(table.needs_payment)
        shown = self.client.get("/staff/").content.decode()
        article = _table_article(_tables_html(shown), 4)
        self.assertEqual("4 Needs cleaning", _tables_region(shown)[3])
        self.assertIn("Order received", article)
        self.assertNotIn("Order paid", article)
        self.assertNotIn(">Paid<", article)
        self.assertIn("Paid", _ticket(shown, order.public_number))

    def test_replacing_table_codes_retires_the_old_qr(self):
        token = Table.objects.get(number=3).token
        self.client.get(f"/t/{token}/")
        self.assertIn("You're at table 3", self.client.get("/").content.decode())

        staff = Client()
        staff.login(username="staff", password="restora")
        page = staff.get("/staff/tables/codes/")
        self.assertContains(page, f"/t/{token}/")
        replaced = staff.post("/staff/tables/codes/replace/")
        self.assertRedirects(replaced, "/staff/tables/codes/")
        self.assertNotEqual(Table.objects.get(number=3).token, token)

        self.client.get(f"/t/{token}/")
        self.assertIn("No table detected", self.client.get("/").content.decode())
        fresh = Table.objects.get(number=3).token
        self.client.get(f"/t/{fresh}/")
        self.assertIn("You're at table 3", self.client.get("/").content.decode())

    def test_a_guest_cannot_change_a_table_status(self):
        response = self.client.post("/staff/tables/4/", {"status": "paid"})

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Table.objects.get(number=4).status, Table.Status.READY)

    def test_staff_sees_a_placed_order_on_the_board(self):
        order = _order(table=3)
        self.client.login(username="staff", password="restora")

        response = self.client.get("/staff/")
        body = response.content.decode()
        self.assertEqual(response.status_code, 200)
        self.assertIn("Received", body)
        self.assertIn("Waiting to be started", body)
        self.assertIn("Preparing", body)
        self.assertIn("Ready", body)
        self.assertIn("Completed", body)
        self.assertIn("Cancelled", body)
        self.assertIn(f"Table {order.table.number}", body)
        self.assertIn(order.public_number, body)
        self.assertIn(f'id="order-sheet-{order.id}"', _ticket(body, order.public_number))
        self.assertIn("2 ×", body)
        self.assertIn("Cafe Latte", body)
        self.assertIn("Order board", body)
        self.assertIn("Table overview", body)
        self.assertIn('href="/"', body)

    def test_staff_cannot_place_an_order_from_the_menu(self):
        latte = MenuItem.objects.get(name="Cafe Latte")
        self.client.login(username="staff", password="restora")

        response = self.client.post(
            "/orders/",
            data=json.dumps({"table": 12, "items": [{"id": latte.id, "quantity": 1}]}),
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("Staff cannot place an order.", response.json()["error"])
        self.assertFalse(Order.objects.exists())

    def test_only_a_received_order_can_be_cancelled(self):
        received = _order(table=3)
        preparing = _order(table=4)
        preparing.status = Order.Status.PREPARING
        preparing.save(update_fields=["status"])
        self.client.login(username="staff", password="restora")

        body = self.client.get("/staff/").content.decode()
        self.assertIn("Cancel order", _ticket(body, received.public_number))
        self.assertNotIn("Cancel order", _ticket(body, preparing.public_number))

        cancelled = self.client.post(
            f"/staff/orders/{received.id}/",
            {"status": Order.Status.CANCELLED},
        )
        self.assertEqual(cancelled.status_code, 200)
        received.refresh_from_db()
        self.assertEqual(received.status, Order.Status.CANCELLED)

        refused = self.client.post(
            f"/staff/orders/{preparing.id}/",
            {"status": Order.Status.CANCELLED},
        )
        self.assertEqual(refused.status_code, 400)
        preparing.refresh_from_db()
        self.assertEqual(preparing.status, Order.Status.PREPARING)

    def test_staff_moves_an_order_to_preparing(self):
        order = _order(table=5)
        self.client.login(username="staff", password="restora")

        response = self.client.post(
            f"/staff/orders/{order.id}/",
            {"status": Order.Status.PREPARING},
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], Order.Status.PREPARING)
        order.refresh_from_db()
        self.assertEqual(order.status, Order.Status.PREPARING)

    def test_someone_who_is_not_staff_cannot_open_the_board(self):
        User.objects.create_user("visitor", password="not-staff-1")
        self.client.login(username="visitor", password="not-staff-1")

        response = self.client.get("/staff/")
        self.assertRedirects(response, "/staff/login/?next=/staff/")

        denied = self.client.post(
            "/staff/orders/997b25b3-40d2-47ae-aeb1-daa9d60b4aa4/",
            {"status": Order.Status.READY},
        )
        self.assertEqual(denied.status_code, 302)


def _tables_html(body):
    match = re.search(r"<h2\b[^>]*>\s*Table overview\s*</h2>", body)
    if match is None:
        return ""
    rest = body[match.end():]
    following = re.search(r'<section class="kitchen"', rest)
    return rest[: following.start()] if following else rest


def _table_article(html, number):
    for article in re.findall(r"<article\b[^>]*>(.*?)</article>", html, flags=re.S):
        if re.search(rf"<h3>\s*Table\s+{number}\s*</h3>", article):
            return article
    return ""


def _tables_region(body):
    html = _tables_html(body)
    pairs = []
    for article in re.findall(r"<article\b[^>]*>(.*?)</article>", html, flags=re.S):
        number = re.search(r"<h3>\s*Table\s+(\d+)\s*</h3>", article).group(1)
        label = re.search(r"<option[^>]*\bselected\b[^>]*>([^<]+)", article).group(1).strip()
        pairs.append(f"{number} {label}")
    return pairs


def _ticket(body, public_number):
    for article in re.findall(r"<article\b[^>]*>(.*?)</article>", body, flags=re.S):
        if public_number in article:
            return article
    return ""


def _order(table):
    order = Order.objects.create(table=Table.objects.get(number=table))
    OrderLine.objects.create(
        order=order,
        name="Cafe Latte",
        quantity=2,
        unit_price=Decimal("5.00"),
    )
    return order
