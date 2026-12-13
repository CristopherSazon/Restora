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


_COUNT_WORDS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
}
_PEOPLE_WORD = re.compile(
    r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s+"
    r"(?:people|persons|person|guests|pax)\b",
    re.IGNORECASE,
)
_COUNT_WORD = re.compile(
    r"\b(\d+|an|a|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s+vegetarians?\b",
    re.IGNORECASE,
)
_FACTS = (
    ("shrimp_paste", re.compile(r"\b(?:shrimp paste|bagoong)\b", re.IGNORECASE)),
    ("vegetarian", re.compile(r"\bvegetarians?\b", re.IGNORECASE)),
    ("spicy", re.compile(r"\bspicy\b", re.IGNORECASE)),
    ("nuts", re.compile(r"\b(?:peanuts|peanut|nuts|nut)\b", re.IGNORECASE)),
)
_NO_WORDS = {"not", "no", "non", "without", "nobody", "doesnt", "isnt"}


def headcount(message):
    text = message or ""
    found = _first_number(PEOPLE, text)
    if found is None:
        word = _PEOPLE_WORD.search(text)
        found = _COUNT_WORDS[word.group(1).lower()] if word else None
    if found is None:
        bare = re.fullmatch(r"\s*(\d{1,2})\s*", text)
        found = int(bare.group(1)) if bare else None
    if found is None:
        bare_word = re.fullmatch(
            r"\s*(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\s*",
            text,
            re.IGNORECASE,
        )
        found = _COUNT_WORDS[bare_word.group(1).lower()] if bare_word else None
    if found is None:
        return None
    people = int(found)
    if people < 1:
        return None
    return min(people, 30)


def _has_party_words(message):
    text = message or ""
    has_people = PEOPLE.search(text) is not None or _PEOPLE_WORD.search(text) is not None
    return has_people and (BUDGET.search(text) is not None or "$" in text)


def plan_meal(budget, people, can_add, preference=""):
    require, covers = _party_rules(meal_rules(preference), people)
    sharing = menu_items("For sharing")
    allowed = [item for item in sharing if _allows(item, require)]
    rice_choices = [item for item in allowed if "rice" in item.name.lower()]
    dishes = [item for item in allowed if item not in rice_choices]
    if not dishes or (covers and not any(_matches_cover(item, covers) for item in dishes)):
        return _none("Nothing on the sharing menu fits those limits.")
    picked = _preferred(dishes, _food_preference(preference))
    if picked is None:
        return _none(
            "The sharing menu does not list that. "
            "What kind of food do you want? Noodles, pork, chicken, vegetables, or anything."
        )
    dishes = picked
    rice = rice_choices[0] if rice_choices else None
    rice_qty = _trays(rice, people) if rice is not None else 0
    rice_cost = rice.price * rice_qty if rice is not None else Decimal("0")
    target = min(4, max(1, (people + 2) // 3))
    best = None
    for size in range(1, min(target, len(dishes)) + 1):
        for combo in combinations(dishes, size):
            if not _combo_covers(combo, covers):
                continue
            lines = [(rice, rice_qty)] if rice is not None else []
            total = rice_cost
            fits = True
            shared = size > 1
            for dish in combo:
                qty = _qty(dish, people, shared, covers)
                cost = dish.price * qty
                if total + cost > budget:
                    fits = False
                    break
                total += cost
                lines.append((dish, qty))
            if fits and (best is None or (size, total) > best[0]):
                best = ((size, total), lines, total)
    if best is None:
        return _over_budget(dishes, covers, people, rice, rice_cost, budget)
    _, lines, total = best
    names = [_line_name(item, qty) for item, qty in lines]
    limits = _limit_phrase(require, covers)
    prefix = f"For {people} people, ${total:.2f} of the ${budget:.2f}"
    reply = f"{prefix}, {limits}: {', '.join(names)}." if limits else f"{prefix}: {', '.join(names)}."
    picks = [
        {
            "id": item.id,
            "name": item.name,
            "price": f"{item.price * qty:.2f}",
            "reason": _pick_reason(item, qty, covers, people),
            "quantity": qty,
        }
        for item, qty in lines
    ]
    return {"reply": reply, "picks": picks, "add": [], "pairing": None}


def meal_rules(message):
    text = message or ""
    require = []
    cover = []
    seen = set()
    found = []
    for key, pattern in _FACTS:
        for match in pattern.finditer(text):
            found.append((match.start(), key, match))
    found.sort()
    counted = _COUNT_WORD.search(text)
    for _start, key, match in found:
        if key in seen:
            continue
        seen.add(key)
        if key == "vegetarian" and counted is not None and counted.start() <= match.start() <= counted.end():
            cover.append(("vegetarian", _word_count(counted.group(1))))
            continue
        require.append((key, not _negated(text, match)))
    return require, cover


def _party_rules(rules, people):
    require, cover = rules
    require = list(require)
    covers = []
    for key, count in cover:
        if count >= people:
            if (key, True) not in require:
                require.append((key, True))
        else:
            covers.append((key, count))
    return require, covers


def _allows(item, require):
    return all(bool(getattr(item, key)) is want for key, want in require)


def _matches_cover(item, covers):
    return any(getattr(item, key) for key, _count in covers)


def _combo_covers(combo, covers):
    return all(any(getattr(dish, key) for dish in combo) for key, _count in covers)


def _qty(dish, people, shared, covers):
    for key, count in covers:
        if getattr(dish, key) and count < people:
            return ceil(count / dish.serves)
    return _trays(dish, people, shared)


def _over_budget(dishes, covers, people, rice, rice_cost, budget):
    chosen = _minimum_dishes(dishes, covers, people)
    if not chosen:
        return _none("Nothing on the sharing menu fits those limits.")
    total = rice_cost
    for dish in chosen:
        total += dish.price * _qty(dish, people, False, covers)
    with_rice = "with rice and " if rice is not None else "with "
    return _none(
        f"A sharing meal for {people} starts at ${total:.2f} "
        f"{with_rice}{chosen[-1].name}. That is over ${budget:.2f}."
    )


def _minimum_dishes(dishes, covers, people):
    if not covers:
        return [min(dishes, key=lambda item: item.price * _trays(item, people, False))]
    chosen = []
    for key, count in covers:
        options = [item for item in dishes if getattr(item, key)]
        if not options:
            return []
        chosen.append(min(options, key=lambda item: item.price * ceil(count / item.serves)))
    return chosen


def _limit_phrase(require, covers):
    parts = []
    for key, want in require:
        parts.append(_REQUIRE_PHRASE[(key, want)])
    for key, count in covers:
        if key == "vegetarian" and count == 1:
            parts.append("with a vegetarian dish")
        elif key == "vegetarian":
            parts.append(f"a vegetarian dish for {count}")
    return ", ".join(parts)


_REQUIRE_PHRASE = {
    ("vegetarian", True): "vegetarian",
    ("vegetarian", False): "no vegetarian dishes",
    ("spicy", True): "spicy",
    ("spicy", False): "not spicy",
    ("shrimp_paste", True): "with shrimp paste",
    ("shrimp_paste", False): "no shrimp paste",
    ("nuts", True): "with nuts",
    ("nuts", False): "no nuts",
}


def _pick_reason(item, qty, covers, people):
    for key, count in covers:
        if getattr(item, key) and count < people:
            return f"Vegetarian. {_reason(item, qty)}"
    return _reason(item, qty)


def _none(reply):
    return {"reply": reply, "picks": [], "add": [], "pairing": None}


def _negated(text, match):
    before = text[max(0, match.start() - 40):match.start()].split()[-4:]
    return any(word.lower() in _NO_WORDS for word in before)


def _word_count(raw):
    if raw.isdigit():
        return int(raw)
    return _COUNT_WORDS.get(raw.lower(), 1)


def _food_preference(preference):
    text = preference or ""
    text = re.sub(
        r"\b(?:shrimp paste|bagoong|vegetarians?|spicy|peanuts|peanut|nuts|nut)\b",
        " ",
        text,
        flags=re.IGNORECASE,
    )
    text = re.sub(
        r"\b(?:people|persons|person|guests|pax|budget|dollars|usd|nobody|gets|"
        r"one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",
        " ",
        text,
        flags=re.IGNORECASE,
    )
    return text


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
