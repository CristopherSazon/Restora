import re
from decimal import Decimal, InvalidOperation

from apps.ai.services.prompt_service import render

_MONEY = re.compile(r"\b(?:bucks|buck|dollars|dollar|budget)\b|\$", re.IGNORECASE)
_PARTY = re.compile(
    r"\b(?:dozen|people|persons|person|guests|pax|party)\b|\bof us\b|\btable of\b",
    re.IGNORECASE,
)


def wants_spoken_order(message):
    text = message or ""
    return _MONEY.search(text) is not None and _PARTY.search(text) is not None


def constraint_instructions():
    return render(
        "You read one cafe order and return only numbers and diet facts.",
        "Do not name a dish, a price, or a menu item.",
        "people is a whole number. budget is a dollar amount.",
        "vegetarian is all, one, or none. one means a single guest needs a vegetarian dish.",
        "shrimp_paste, nuts, and spicy are true, false, or null. null means they did not say.",
        "false means they want that fact left out. Skip the bagoong means shrimp_paste false.",
        "Does not eat meat means vegetarian one, unless they say everyone or all.",
        'Reply with JSON: {"people": 0, "budget": "0.00", "vegetarian": "none", '
        '"shrimp_paste": null, "nuts": null, "spicy": null}',
    )


def read_constraints(data):
    if not isinstance(data, dict):
        return None
    people = _whole(data.get("people"))
    budget = _money(data.get("budget"))
    if people is None or people < 1 or people > 30 or budget is None or budget <= 0:
        return None
    return {"people": people, "budget": budget, "preference": _preference(data)}


def _preference(data):
    parts = []
    vegetarian = str(data.get("vegetarian") or "none").strip().lower()
    if vegetarian in {"all", "everyone", "every", "true", "yes"}:
        parts.append("vegetarian")
    elif vegetarian in {"one", "1", "a", "single"}:
        parts.append("one vegetarian")
    for key, yes, no in (
        ("shrimp_paste", "shrimp paste", "no shrimp paste"),
        ("nuts", "nuts", "no nuts"),
        ("spicy", "spicy", "not spicy"),
    ):
        flag = _flag(data.get(key))
        if flag is True:
            parts.append(yes)
        elif flag is False:
            parts.append(no)
    return " ".join(parts)


def _flag(value):
    if isinstance(value, bool) or value is None:
        return value
    text = str(value).strip().lower()
    if text in {"true", "yes"}:
        return True
    if text in {"false", "no", "null", "none", ""}:
        return False if text in {"false", "no"} else None
    return None


def _whole(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    text = str(value).strip()
    if text.isdigit():
        return int(text)
    return None


def _money(value):
    text = str(value).strip().replace("$", "").replace(",", "")
    try:
        amount = Decimal(text)
    except (InvalidOperation, ValueError):
        return None
    return amount.quantize(Decimal("0.01"))
