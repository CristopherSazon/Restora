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
    people = headcount(message)
    budget = money_amount(message)
    if people is None or budget is None or not _has_party_words(message):
        return None
    return {"people": people, "budget": budget}


def money_amount(message):
    found = _first_number(BUDGET, message or "")
    if found is None:
        bare = re.fullmatch(r"\s*\$?\s*(\d+(?:\.\d{1,2})?)\s*", message or "")
        found = Decimal(bare.group(1)) if bare else None
    if found is None:
        return None
    return Decimal(found)


def headcount(message):
    found = _first_number(PEOPLE, message or "")
    if found is None:
        bare = re.fullmatch(r"\s*(\d{1,2})\s*", message or "")
        found = int(bare.group(1)) if bare else None
    if found is None:
        return None
    people = int(found)
    if people < 1:
        return None
    return min(people, 30)


def _has_party_words(message):
    text = message or ""
    return PEOPLE.search(text) is not None and (
        BUDGET.search(text) is not None or "$" in text
    )


def plan_meal(budget, people, can_add, preference=""):
    sharing = menu_items("For sharing")
    rice_choices = [item for item in sharing if "rice" in item.name.lower()]
    dishes = [item for item in sharing if item not in rice_choices]
    picked = _preferred(dishes, preference)
    if picked is None:
        return {
            "reply": (
                "The sharing menu does not list that. "
                "What kind of food do you want? Noodles, pork, chicken, vegetables, or anything."
            ),
            "picks": [],
            "add": [],
            "pairing": None,
        }
    dishes = picked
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
            "quantity": qty,
        }
        for item, qty in lines
    ]
    return {"reply": reply, "picks": picks, "add": [], "pairing": None}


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


_SKIP = {"the", "and", "for", "you", "want", "like", "some", "with", "food", "kind", "just", "please", "that", "this"}
_OPEN = ("anything", "whatever", "surprise", "you choose", "you pick", "filipino", "no preference")


def _preferred(dishes, preference):
    text = (preference or "").lower()
    if any(phrase in text for phrase in _OPEN):
        return dishes
    words = [word for word in re.findall(r"[a-z]+", text) if len(word) > 2 and word not in _SKIP]
    if not words:
        return dishes
    matched = [
        item for item in dishes
        if any(word in f"{item.name} {item.description}".lower() for word in words)
    ]
    return matched or None


def _first_number(pattern, text):
    found = pattern.search(text)
    if found is None:
        return None
    raw = next(group for group in found.groups() if group)
    return Decimal(raw) if "." in raw else int(raw)
