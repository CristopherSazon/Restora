import re
from math import ceil

_FINISH = re.compile(
    r"\bfinish (?:this |my |the )?order\b|\bwhat(?:'s| is) missing\b",
    re.IGNORECASE,
)
_DRINKS = {"Coffee", "Drinks"}
_FOOD = {"Breakfast", "Lunch", "Pastries", "For sharing"}


def wants_finish(message):
    return _FINISH.search(message or "") is not None


def finish_order(raw, items, can_add):
    chosen = _chosen(raw, items)
    if not chosen:
        return _result("What would you like? I can look at the menu with you.")
    rice_gap = _rice_gap(chosen, items)
    if rice_gap is not None:
        item, qty = rice_gap
        return _suggest(item, qty, f"Rice for {_fed(chosen)}.", can_add)
    drinks = [item for item, _qty in chosen if item.category in _DRINKS]
    foods = [item for item, _qty in chosen if item.category in _FOOD]
    if drinks and not foods:
        pastry = _first(items, "Pastries")
        if pastry is not None:
            return _suggest(pastry, 1, "A pastry with the coffee.", can_add)
    if foods and not drinks:
        drink = _first(items, "Coffee")
        if drink is not None:
            return _suggest(drink, 1, "A drink with the food.", can_add)
    return _result("Nothing is missing.")


def _rice_gap(chosen, items):
    mains = [
        (item, qty)
        for item, qty in chosen
        if item.category == "For sharing" and "rice" not in item.name.lower()
    ]
    if not mains:
        return None
    fed = max(item.serves * qty for item, qty in mains)
    have = sum(
        item.serves * qty
        for item, qty in chosen
        if item.category == "For sharing" and "rice" in item.name.lower()
    )
    if have >= fed:
        return None
    rice = next((item for item in items.values() if "rice" in item.name.lower()), None)
    if rice is None:
        return None
    return rice, ceil((fed - have) / rice.serves)


def _fed(chosen):
    return max(
        item.serves * qty
        for item, qty in chosen
        if item.category == "For sharing" and "rice" not in item.name.lower()
    )


def _first(items, category):
    found = [item for item in items.values() if item.category == category]
    found.sort(key=lambda item: item.display_order)
    return found[0] if found else None


def _chosen(raw, items):
    if not isinstance(raw, list):
        return []
    chosen = []
    for row in raw[:20]:
        if not isinstance(row, dict):
            continue
        item = items.get(_number(row.get("id")))
        qty = _number(row.get("quantity"))
        if item is None or qty is None or qty < 1:
            continue
        chosen.append((item, min(qty, 12)))
    return chosen


def _suggest(item, qty, reason, can_add):
    name = item.name if qty == 1 else f"{qty} {item.name}"
    pick = {
        "id": item.id,
        "name": item.name,
        "price": f"{item.price * qty:.2f}",
        "reason": reason,
        "quantity": qty,
    }
    add = [{"id": item.id, "name": item.name, "quantity": qty}] if can_add else []
    return {"reply": f"Add {name}.", "picks": [pick], "add": add, "pairing": None}


def _result(reply):
    return {"reply": reply, "picks": [], "add": [], "pairing": None}


def _number(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None
