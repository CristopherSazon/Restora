from dataclasses import dataclass

from apps.menu.models import MenuCategory, MenuItem


@dataclass(frozen=True)
class Category:
    name: str
    menu_items: tuple


@dataclass(frozen=True)
class Item:
    id: int
    name: str
    description: str
    price: object
    category: str
    badge: str | None
    display_order: int
    photo: str
    serves: int
    vegetarian: bool
    spicy: bool
    shrimp_paste: bool
    nuts: bool


def categories():
    rows = MenuCategory.objects.prefetch_related("menu_items")
    return tuple(
        Category(name=category.name, menu_items=tuple(_item(item) for item in category.menu_items.all()))
        for category in rows
    )


def menu_items(category=None):
    rows = MenuItem.objects.select_related("category")
    if category is not None:
        rows = rows.filter(category__name=category)
    return tuple(_item(item) for item in rows)


def _item(item):
    return Item(
        id=item.id,
        name=item.name,
        description=item.description,
        price=item.price,
        category=item.category.name,
        badge=item.badge or None,
        display_order=item.display_order,
        photo=item.photo,
        serves=item.serves,
        vegetarian=item.vegetarian,
        spicy=item.spicy,
        shrimp_paste=item.shrimp_paste,
        nuts=item.nuts,
    )
