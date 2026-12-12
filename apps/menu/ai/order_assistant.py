import json

from apps.ai.services.llm_service import AIError, complete
from apps.ai.services.prompt_service import render
from apps.menu.ai.group_meal import party_request, plan_meal
from apps.menu.ai.recommendations import from_model
from apps.menu.catalog import menu_items


def instructions(items, can_add, added):
    lines = "\n".join(
        f"{item.id} | {item.name} | {item.category} | ${item.price} | feeds {item.serves} | {item.description}"
        for item in items
    )
    added_line = f"The guest just added {added.name}." if added else "The guest has not just added an item."
    ordering = "This guest can add items to the order." if can_add else "This guest can only browse. Leave add empty."
    return render(
        "You are Ai Server. You help a cafe guest use the menu below. Use only these items. "
        "Never invent a dish, a price, or an ingredient. "
        "The messages are one conversation. Answer the latest one.",
        "For sharing dishes are trays for the table. The feeds number is how many people one tray covers. "
        "If they want a group meal and leave out a budget or how many people, ask for the missing number and leave add empty.",
        "If they ask what is in an item, or whether it is vegetarian or contains something, "
        "answer only from that item's name, category, and description. "
        "If the menu text does not say, say that the menu does not say.",
        "picks are the items that answer the question, at most 3, each with a short reason.",
        "add is filled only when they ask you to add or order something. Each quantity is a whole number.",
        "pairing is one other item that goes with what they added or with the picks: "
        "a drink or pastry with food, or food with a drink. Use null when nothing fits.",
        ordering,
        added_line,
        'Reply with JSON: {"reply": "", "picks": [{"id": 0, "reason": ""}], '
        '"add": [{"id": 0, "quantity": 1}], "pairing": {"id": 0, "reason": ""}}',
        f"Menu:\n{lines}",
    )


def answer(message, added_id, can_add, history=None):
    items = {item.id: item for item in menu_items()}
    added = items.get(_number(added_id))
    text = " ".join(str(message or "").split())[:400]
    party = party_request(text)
    if party is not None:
        return plan_meal(party["budget"], party["people"], can_add)
    if not text and added is None:
        raise AIError("Ask about the menu.")
    user = text or f"Suggest one pairing for {added.name}."
    try:
        raw = complete(instructions(items.values(), can_add, added), _conversation(history, user))
        data = json.loads(_json_text(raw))
    except AIError as error:
        if error.message == "The assistant is not set up yet.":
            raise AIError("Ai Server is not set up yet.")
        if error.message == "The assistant could not answer that.":
            raise AIError("Ai Server could not answer that.")
        raise
    except (json.JSONDecodeError, TypeError, ValueError):
        raise AIError("Ai Server could not answer that.")
    if not isinstance(data, dict):
        raise AIError("Ai Server could not answer that.")
    return from_model(data, items, added, can_add)


def _conversation(history, user):
    turns = []
    if isinstance(history, list):
        for turn in history[-12:]:
            if not isinstance(turn, dict) or turn.get("role") not in {"user", "assistant"}:
                continue
            content = " ".join(str(turn.get("content") or "").split())[:400]
            if content:
                turns.append({"role": turn["role"], "content": content})
    turns.append({"role": "user", "content": user})
    return turns


def _number(value):
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _json_text(raw):
    text = str(raw).strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0]
    return text
