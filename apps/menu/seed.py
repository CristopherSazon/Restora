from decimal import Decimal

# One list owns the live menu. Photos are files saved with the app.
MENU = (
    ("Breakfast", 1),
    ("Lunch", 2),
    ("Coffee", 3),
    ("Drinks", 4),
    ("Pastries", 5),
)

ITEMS = (
    (1, "Breakfast", Decimal("14.00"), "BESTSELLER", "Avocado Toast", "Smashed avocado, poached eggs, chili flakes & sourdough.", "menu/cafe-table.png"),
    (2, "Breakfast", Decimal("13.50"), "A LITTLE SWEET", "Berry Pancakes", "Fluffy pancakes, seasonal berries & maple syrup.", "menu/pancakes.png"),
    (3, "Breakfast", Decimal("12.00"), "HOUSE FAVORITE", "Breakfast Bun", "Free-range egg, melted cheese & greens on brioche.", "menu/breakfast.png"),
    (4, "Coffee", Decimal("5.00"), "BARISTA FAVORITE", "Cafe Latte", "Our signature espresso with silky steamed milk.", "menu/coffee.png"),
    (5, "Coffee", Decimal("4.75"), "", "Flat White", "Double espresso topped with velvety microfoam.", "menu/coffee.png"),
    (6, "Pastries", Decimal("11.00"), "", "Maple Pancakes", "A golden stack served with real maple syrup.", "menu/pancakes.png"),
    (10, "Lunch", Decimal("16.00"), "", "Chicken Avocado Sandwich", "Grilled chicken, avocado, tomato and greens on toasted sourdough.", "menu/chicken-avocado-sandwich.webp"),
    (11, "Lunch", Decimal("15.00"), "", "Mediterranean Grain Bowl", "Quinoa, chickpeas, cucumber, feta and hummus.", "menu/mediterranean-grain-bowl.webp"),
    (12, "Lunch", Decimal("14.00"), "", "Tomato Mozzarella Panini", "Melted mozzarella, tomato and basil on grilled sourdough.", "menu/tomato-mozzarella-panini.webp"),
    (13, "Lunch", Decimal("16.00"), "", "Chicken Caesar Salad", "Grilled chicken, crisp romaine, parmesan and croutons.", "menu/chicken-caesar-salad.webp"),
    (14, "Lunch", Decimal("18.00"), "", "Mushroom Swiss Burger", "Beef patty, sautéed mushrooms and Swiss cheese with fries.", "menu/mushroom-swiss-burger.webp"),
    (15, "Lunch", Decimal("19.00"), "", "Salmon Grain Bowl", "Seared salmon, quinoa, avocado and greens with sesame dressing.", "menu/salmon-grain-bowl.webp"),
    (16, "Lunch", Decimal("14.00"), "", "Roasted Vegetable Wrap", "Roasted vegetables, greens and hummus in a soft tortilla.", "menu/roasted-vegetable-wrap.webp"),
    (17, "Lunch", Decimal("15.00"), "", "Tomato Soup & Grilled Cheese", "Creamy tomato soup served with a golden grilled cheese.", "menu/tomato-soup-grilled-cheese.webp"),
    (18, "Lunch", Decimal("16.00"), "", "Pesto Pasta", "Pasta tossed in basil pesto with cherry tomatoes and parmesan.", "menu/pesto-pasta.webp"),
    (19, "Lunch", Decimal("15.00"), "", "Falafel Salad", "Crispy falafel, fresh greens and vegetables with tahini.", "menu/falafel-salad.webp"),
)


# Photos are Wikimedia Commons files, saved with the app. See the file title for the author and license.
SHARING = (
    (20, Decimal("10.00"), 4, "Garlic Fried Rice", "Day-old rice fried with garlic. Feeds 4.", "menu/garlic-fried-rice.webp"),
    (21, Decimal("16.00"), 6, "Lumpiang Shanghai", "Crisp pork and vegetable spring rolls. Feeds 6.", "menu/lumpiang-shanghai.webp"),
    (22, Decimal("22.00"), 6, "Pancit Canton", "Egg noodles stir-fried with pork, shrimp, and vegetables. Feeds 6.", "menu/pancit-canton.webp"),
    (23, Decimal("24.00"), 6, "Pancit Palabok", "Rice noodles in shrimp sauce with egg, tinapa, and chicharon. Feeds 6.", "menu/pancit-palabok.webp"),
    (24, Decimal("28.00"), 4, "Chicken Adobo", "Chicken braised in soy sauce, vinegar, garlic, and bay leaf. Feeds 4.", "menu/chicken-adobo.webp"),
    (25, Decimal("26.00"), 4, "Pork Adobo", "Pork belly braised in soy sauce, vinegar, garlic, and peppercorn. Feeds 4.", "menu/pork-adobo.webp"),
    (26, Decimal("24.00"), 4, "Bicol Express", "Pork in coconut milk with chili and shrimp paste. Feeds 4.", "menu/bicol-express.webp"),
    (27, Decimal("34.00"), 4, "Lechon Kawali", "Deep-fried pork belly with crisp skin, served with a vinegar dip. Feeds 4.", "menu/lechon-kawali.webp"),
    (28, Decimal("32.00"), 4, "Inihaw na Liempo", "Grilled pork belly with a soy, vinegar, and calamansi dip. Feeds 4.", "menu/inihaw-na-liempo.webp"),
    (29, Decimal("30.00"), 6, "Sinigang na Baboy", "Pork, radish, eggplant, and kangkong in sour tamarind broth. Feeds 6.", "menu/sinigang-na-baboy.webp"),
    (30, Decimal("36.00"), 6, "Kare-Kare", "Oxtail, eggplant, and string beans in peanut sauce, with shrimp paste on the side. Feeds 6.", "menu/kare-kare.webp"),
    (31, Decimal("34.00"), 6, "Beef Caldereta", "Beef stewed with tomato, potato, carrot, bell pepper, and olives. Feeds 6.", "menu/beef-caldereta.webp"),
    (32, Decimal("48.00"), 8, "Crispy Pata", "Deep-fried pork knuckle for the center of the table. Feeds 8.", "menu/crispy-pata.webp"),
    (33, Decimal("20.00"), 4, "Pinakbet", "Squash, eggplant, bitter melon, and long beans sautéed with shrimp paste. Feeds 4.", "menu/pinakbet.webp"),
    (34, Decimal("18.00"), 4, "Laing", "Taro leaves simmered in coconut milk with chili and shrimp paste. Feeds 4.", "menu/laing.webp"),
    (35, Decimal("12.00"), 4, "Ensaladang Talong", "Roasted eggplant with tomato, onion, and salted egg. Feeds 4.", "menu/ensaladang-talong.webp"),
)


# vegetarian, spicy, shrimp paste, nuts. Eggs and dairy stay vegetarian.
# Pesto counts as nuts. Peanut sauce counts as nuts. Shrimp paste is not vegetarian.
DIET = {
    "Avocado Toast": (True, True, False, False),
    "Berry Pancakes": (True, False, False, False),
    "Breakfast Bun": (True, False, False, False),
    "Cafe Latte": (True, False, False, False),
    "Flat White": (True, False, False, False),
    "Maple Pancakes": (True, False, False, False),
    "Chicken Avocado Sandwich": (False, False, False, False),
    "Mediterranean Grain Bowl": (True, False, False, False),
    "Tomato Mozzarella Panini": (True, False, False, False),
    "Chicken Caesar Salad": (False, False, False, False),
    "Mushroom Swiss Burger": (False, False, False, False),
    "Salmon Grain Bowl": (False, False, False, False),
    "Roasted Vegetable Wrap": (True, False, False, False),
    "Tomato Soup & Grilled Cheese": (True, False, False, False),
    "Pesto Pasta": (True, False, False, True),
    "Falafel Salad": (True, False, False, False),
    "Garlic Fried Rice": (True, False, False, False),
    "Lumpiang Shanghai": (False, False, False, False),
    "Pancit Canton": (False, False, False, False),
    "Pancit Palabok": (False, False, False, False),
    "Chicken Adobo": (False, False, False, False),
    "Pork Adobo": (False, False, False, False),
    "Bicol Express": (False, True, True, False),
    "Lechon Kawali": (False, False, False, False),
    "Inihaw na Liempo": (False, False, False, False),
    "Sinigang na Baboy": (False, False, False, False),
    "Kare-Kare": (False, False, True, True),
    "Beef Caldereta": (False, False, False, False),
    "Crispy Pata": (False, False, False, False),
    "Pinakbet": (False, False, True, False),
    "Laing": (False, True, True, False),
    "Ensaladang Talong": (True, False, False, False),
}


def apply_diet(apps, schema_editor):
    MenuItem = apps.get_model("menu", "MenuItem")
    for name, flags in DIET.items():
        vegetarian, spicy, shrimp_paste, nuts = flags
        MenuItem.objects.filter(name=name).update(
            vegetarian=vegetarian,
            spicy=spicy,
            shrimp_paste=shrimp_paste,
            nuts=nuts,
        )


def load_sharing(apps, schema_editor):
    MenuCategory = apps.get_model("menu", "MenuCategory")
    MenuItem = apps.get_model("menu", "MenuItem")
    category, _ = MenuCategory.objects.get_or_create(
        name="For sharing",
        defaults={"position": 6},
    )
    for order, price, serves, name, description, photo in SHARING:
        MenuItem.objects.get_or_create(
            name=name,
            defaults={
                "display_order": order,
                "category": category,
                "price": price,
                "badge": f"FEEDS {serves}",
                "description": description,
                "photo": photo,
                "serves": serves,
            },
        )


def load_menu(apps, schema_editor):
    MenuCategory = apps.get_model("menu", "MenuCategory")
    MenuItem = apps.get_model("menu", "MenuItem")
    categories = {
        name: MenuCategory.objects.create(name=name, position=position)
        for name, position in MENU
    }
    for order, category, price, badge, name, description, photo in ITEMS:
        MenuItem.objects.create(
            display_order=order,
            category=categories[category],
            price=price,
            badge=badge,
            name=name,
            description=description,
            photo=photo,
        )
