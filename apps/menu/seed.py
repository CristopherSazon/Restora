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
