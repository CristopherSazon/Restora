import re


_FACTS = (
    ("shrimp_paste", re.compile(r"\b(?:shrimp paste|bagoong)\b")),
    ("vegetarian", re.compile(r"\bvegetarian\b")),
    ("spicy", re.compile(r"\bspicy\b")),
    ("nuts", re.compile(r"\b(?:peanuts|peanut|nuts|nut)\b")),
)
_NO_WORDS = {"not", "no", "non", "without", "nobody", "doesnt", "isnt"}
_SAID = {
    "vegetarian": ("is vegetarian", "is not vegetarian"),
    "spicy": ("is spicy", "is not spicy"),
    "shrimp_paste": ("has shrimp paste", "does not have shrimp paste"),
    "nuts": ("has nuts", "does not have nuts"),
}
_LIST = {
    "vegetarian": ("are vegetarian", "are not vegetarian"),
    "spicy": ("are spicy", "are not spicy"),
    "shrimp_paste": ("have shrimp paste", "do not have shrimp paste"),
    "nuts": ("have nuts", "do not have nuts"),
}
_REASON = {
    "vegetarian": ("Vegetarian.", "Not vegetarian."),
    "spicy": ("Spicy.", "Not spicy."),
    "shrimp_paste": ("Has shrimp paste.", "No shrimp paste."),
    "nuts": ("Has nuts.", "No nuts."),
}


def diet_answer(message, items):
    text = _fold(message)
    if not text:
        return None
    facts = _facts(text)
    if re.search(r"\bvegan\b", text) and not facts:
        return _result("The menu does not say whether that is vegan.")
    if not facts:
        return None
    named = _named(text, items)
    if named:
        return _about_items(named, facts)
    return _about_menu(items, facts)


def _about_items(named, facts):
    clauses = []
    agrees = []
    for item in named:
        for key, negated in facts:
            value = bool(getattr(item, key))
            said = _SAID[key][0 if value else 1]
            clauses.append(f"{item.name} {said}.")
            agrees.append(value != negated)
    if all(agrees):
        prefix = "Yes. "
    elif not any(agrees):
        prefix = "No. "
    else:
        prefix = ""
    return _result(prefix + " ".join(clauses), [_pick(item, facts) for item in named])


def _about_menu(items, facts):
    matched = [item for item in items if _keeps(item, facts)]
    if not matched:
        return _result("Nothing on the menu matches that.")
    noun = "menu item" if len(matched) == 1 else "menu items"
    detail = " and ".join(_LIST[key][1 if negated else 0] for key, negated in facts)
    return _result(
        f"{len(matched)} {noun} {detail}.",
        [_pick(item, facts) for item in matched],
    )


def _keeps(item, facts):
    return all(bool(getattr(item, key)) != negated for key, negated in facts)


def _pick(item, facts):
    reasons = []
    for key, _negated in facts:
        value = bool(getattr(item, key))
        reasons.append(_REASON[key][0 if value else 1])
    return {
        "id": item.id,
        "name": item.name,
        "price": f"{item.price:.2f}",
        "reason": " ".join(reasons),
    }


def _result(reply, picks=None):
    return {"reply": reply, "picks": picks or [], "add": [], "pairing": None}


def _facts(text):
    found = []
    for key, pattern in _FACTS:
        match = pattern.search(text)
        if match is not None:
            found.append((match.start(), key, _negated(text, match)))
    found.sort()
    return [(key, negated) for _start, key, negated in found]


def _negated(text, match):
    before = text[max(0, match.start() - 40):match.start()].split()[-4:]
    after = text[match.end():].lstrip()
    return any(word in _NO_WORDS for word in before) or after.startswith("free")


def _named(text, items):
    found = []
    spans = []
    ranked = sorted(items, key=lambda item: len(_fold(item.name)), reverse=True)
    for item in ranked:
        name = _fold(item.name)
        match = re.search(rf"(?<![a-z0-9]){re.escape(name)}(?![a-z0-9])", text)
        if match is None or _overlaps(match.span(), spans):
            continue
        spans.append(match.span())
        found.append(item)
    words = set(re.findall(r"[a-z0-9]{4,}", _mask(text, spans)))
    words.update(word[:-1] for word in list(words) if word.endswith("s") and len(word) > 4)
    for item in ranked:
        if item in found:
            continue
        name_words = [word for word in _fold(item.name).split() if len(word) >= 4]
        if any(word in words for word in name_words):
            found.append(item)
    return sorted(found, key=lambda item: item.display_order)


def _overlaps(span, spans):
    start, end = span
    return any(not (end <= left or start >= right) for left, right in spans)


def _mask(text, spans):
    chars = list(text)
    for start, end in spans:
        for index in range(start, end):
            chars[index] = " "
    return "".join(chars)


def _fold(text):
    return " ".join(re.findall(r"[a-z0-9]+", (text or "").lower()))
