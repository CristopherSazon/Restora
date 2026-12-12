DRINKS = {"Coffee", "Drinks"}
SIDES = {"Coffee", "Drinks", "Pastries"}


def from_model(data, items, added, can_add):
    picks = []
    for pick in _rows(data.get("picks"))[:3]:
        item = items.get(_number(pick.get("id")))
        if item is None:
            continue
        picks.append({
            "id": item.id,
            "name": item.name,
            "price": f"{item.price:.2f}",
            "reason": _text(pick.get("reason")),
        })
    added_lines = []
    if can_add:
        for line in _rows(data.get("add")):
            item = items.get(_number(line.get("id")))
            quantity = _number(line.get("quantity"))
            if item is None or quantity is None or quantity < 1:
                continue
            added_lines.append({
                "id": item.id,
                "name": item.name,
                "quantity": min(quantity, 6),
            })
    pairing = None
    raw_pairing = data.get("pairing")
    if isinstance(raw_pairing, dict):
        item = items.get(_number(raw_pairing.get("id")))
        if item is not None and pairs_with(item, added):
            pairing = {
                "id": item.id,
                "name": item.name,
                "price": f"{item.price:.2f}",
                "reason": _text(raw_pairing.get("reason")),
            }
    reply = _text(data.get("reply"), 400) or "Here is what is on the menu."
    return {"reply": reply, "picks": picks, "add": added_lines, "pairing": pairing}


def pairs_with(item, added):
    if added is None:
        return True
    if item.id == added.id:
        return False
    if added.category == "For sharing":
        return item.category == "For sharing"
    if added.category in DRINKS:
        return item.category not in DRINKS
    return item.category in SIDES


def _rows(value):
    return value if isinstance(value, list) else []


def _number(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _text(value, limit=160):
    return " ".join(str(value or "").split())[:limit]
