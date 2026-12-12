import re
from decimal import Decimal
from itertools import combinations
from math import ceil

from apps.menu.catalog import menu_items

PEOPLE = re.compile(
    r"\b(\d{1,2})\s*(?:people|persons|person|guests|pax)\b"
    r"|\b(?:party|table|group)\s+of\s+(\d{1,2})\b"
    r"|\bfor\s+(\d{1,2})\s*(?:people|persons|person|guests|pax|of us)\b"
    r"|\b(\d{1,2})\s+of us\b",
    re.IGNORECASE,
)
BUDGET = re.compile(
    r"\$\s*(\d+(?:\.\d{1,2})?)"
    r"|\b(\d+(?:\.\d{1,2})?)\s*(?:dollars|usd)\b"
    r"|\bbudget(?:\s+of|\s+is)?\s*\$?\s*(\d+(?:\.\d{1,2})?)",
    re.IGNORECASE,
)


def party_request(message):
    text = message or ""
    people = _first_number(PEOPLE, text)
    budget = _first_number(BUDGET, text)
    if people is None or budget is None:
        return None
    people = min(int(people), 30)
    if people < 1:
        return None
    return {"people": people, "budget": Decimal(budget)}


def plan_meal(budget, people, can_add):
    sharing = menu_items("For sharing")
    rice_choices = [item for item in sharing if "rice" in item.name.lower()]
    dishes = [item for item in sharing if item not in rice_choices]
    rice = rice_choices[0]
    rice_qty = _trays(rice, people)
    rice_cost = rice.price * rice_qty
    target = min(4, max(1, (people + 2) // 3))
    best = None
    for size in range(1, target + 1):
        for combo in combinations(dishes, size):
            lines = [(rice, rice_qty)]
            total = rice_cost
            fits = True
            shared = size > 1
            for dish in combo:
                qty = _trays(dish, people, shared)
                cost = dish.price * qty
                if total + cost > budget:
                    fits = False
                    break
                total += cost
                lines.append((dish, qty))
            if fits and (best is None or (size, total) > best[0]):
                best = ((size, total), lines, total)
    if best is None:
        cheapest = min(dishes, key=lambda item: item.price * _trays(item, people, False))
        needed = rice_cost + cheapest.price * _trays(cheapest, people, False)
        return {
            "reply": (
                f"A sharing meal for {people} starts at ${needed:.2f} "
                f"with rice and {cheapest.name}. That is over ${budget:.2f}."
            ),
            "picks": [],
            "add": [],
            "pairing": None,
        }
    _, lines, total = best
    names = [_line_name(item, qty) for item, qty in lines]
    reply = f"For {people} people, ${total:.2f} of the ${budget:.2f}: {', '.join(names)}."
    picks = [
        {
            "id": item.id,
            "name": item.name,
            "price": f"{item.price * qty:.2f}",
            "reason": _reason(item, qty),
        }
        for item, qty in lines
    ]
    added = []
    if can_add:
        added = [
            {"id": item.id, "name": item.name, "quantity": qty}
            for item, qty in lines
        ]
    return {"reply": reply, "picks": picks, "add": added, "pairing": None}


def _trays(item, people, shared=False):
    if shared and item.serves * 4 >= people * 3:
        return 1
    return ceil(people / item.serves)


def _line_name(item, qty):
    if qty == 1:
        return item.name
    return f"{qty} {item.name}"


def _reason(item, qty):
    fed = item.serves * qty
    if qty == 1:
        return f"Feeds {fed}."
    return f"{qty} trays feed {fed}."


def _first_number(pattern, text):
    found = pattern.search(text)
    if found is None:
        return None
    raw = next(group for group in found.groups() if group)
    return Decimal(raw) if "." in raw else int(raw)
