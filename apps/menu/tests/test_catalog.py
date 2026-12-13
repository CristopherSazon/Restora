from decimal import Decimal

from django.test import TestCase

from apps.menu.catalog import categories, menu_items
from apps.menu.models import MenuItem
from apps.menu.seed import DIET, ITEMS, SHARING


class MenuCatalogTests(TestCase):
    def test_categories_follow_filter_order_and_drinks_has_no_items(self):
        found = categories()

        self.assertEqual(
            [category.name for category in found],
            ["Breakfast", "Lunch", "Coffee", "Drinks", "Pastries", "For sharing"],
        )
        drinks = next(category for category in found if category.name == "Drinks")
        self.assertEqual(list(drinks.menu_items), [])

    def test_menu_lists_seeded_items_in_display_order(self):
        self.assertEqual(
            [(item.name, item.category, item.price, item.badge) for item in menu_items()],
            [
                ("Avocado Toast", "Breakfast", Decimal("14.00"), "BESTSELLER"),
                ("Berry Pancakes", "Breakfast", Decimal("13.50"), "A LITTLE SWEET"),
                ("Breakfast Bun", "Breakfast", Decimal("12.00"), "HOUSE FAVORITE"),
                ("Cafe Latte", "Coffee", Decimal("5.00"), "BARISTA FAVORITE"),
                ("Flat White", "Coffee", Decimal("4.75"), None),
                ("Maple Pancakes", "Pastries", Decimal("11.00"), None),
                ("Chicken Avocado Sandwich", "Lunch", Decimal("16.00"), None),
                ("Mediterranean Grain Bowl", "Lunch", Decimal("15.00"), None),
                ("Tomato Mozzarella Panini", "Lunch", Decimal("14.00"), None),
                ("Chicken Caesar Salad", "Lunch", Decimal("16.00"), None),
                ("Mushroom Swiss Burger", "Lunch", Decimal("18.00"), None),
                ("Salmon Grain Bowl", "Lunch", Decimal("19.00"), None),
                ("Roasted Vegetable Wrap", "Lunch", Decimal("14.00"), None),
                ("Tomato Soup & Grilled Cheese", "Lunch", Decimal("15.00"), None),
                ("Pesto Pasta", "Lunch", Decimal("16.00"), None),
                ("Falafel Salad", "Lunch", Decimal("15.00"), None),
                *[
                    (name, "For sharing", price, f"FEEDS {serves}")
                    for _, price, serves, name, _description, _photo in SHARING
                ],
            ],
        )

    def test_every_seeded_item_has_diet_facts(self):
        names = [row[4] for row in ITEMS] + [row[3] for row in SHARING]
        self.assertEqual(sorted(DIET), sorted(names))
        for name, flags in DIET.items():
            item = MenuItem.objects.get(name=name)
            self.assertEqual(
                (item.vegetarian, item.spicy, item.shrimp_paste, item.nuts),
                flags,
            )

    def test_one_category_returns_only_its_items(self):
        self.assertEqual(
            [item.name for item in menu_items("Coffee")],
            ["Cafe Latte", "Flat White"],
        )
        self.assertEqual(list(menu_items("Drinks")), [])
