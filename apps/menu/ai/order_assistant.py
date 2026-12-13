import json

from apps.ai.services.llm_service import AIError, complete
from apps.ai.services.prompt_service import render
from apps.menu.ai.diet import diet_answer
from apps.menu.ai.finish_order import finish_order, wants_finish
from apps.menu.ai.group_meal import headcount, money_amount, party_request, plan_meal
from apps.menu.ai.recommendations import from_model
from apps.menu.ai.spoken_order import constraint_instructions, read_constraints, wants_spoken_order
from apps.menu.catalog import menu_items


def _facts(item):
    return " | ".join((
        f"vegetarian: {'yes' if item.vegetarian else 'no'}",
        f"spicy: {'yes' if item.spicy else 'no'}",
        f"shrimp paste: {'yes' if item.shrimp_paste else 'no'}",
        f"nuts: {'yes' if item.nuts else 'no'}",
    ))


def instructions(items, can_add, added):
    lines = "\n".join(
        f"{item.id} | {item.name} | {item.category} | ${item.price} | feeds {item.serves} | {_facts(item)} | {item.description}"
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
        "If they ask what is in an item, answer only from that item's name, category, and description. "
        "Vegetarian, spicy, shrimp paste, and nuts are yes or no facts on each line. Answer those from the facts. "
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


def answer(message, added_id, can_add, history=None, order=None):
    rows = menu_items()
    items = {item.id: item for item in rows}
    added = items.get(_number(added_id))
    text = " ".join(str(message or "").split())[:400]
    guided = guided_order(text, history, can_add)
    if guided is not None:
        return guided
    party = party_request(text)
    if party is not None:
        return plan_meal(party["budget"], party["people"], can_add, text)
    if wants_finish(text):
        return finish_order(order, items, can_add)
    if wants_spoken_order(text):
        found = read_constraints(_model_json(constraint_instructions(), [{"role": "user", "content": text}]))
        if found is None:
            return _ask("I need a number of people and a budget.")
        return plan_meal(found["budget"], found["people"], can_add, found["preference"])
    diet = diet_answer(text, rows)
    if diet is not None:
        return diet
    if not text and added is None:
        raise AIError("Ask about the menu.")
    user = text or f"Suggest one pairing for {added.name}."
    data = _model_json(instructions(items.values(), can_add, added), _conversation(history, user))
    return from_model(data, items, added, can_add)


def _model_json(system, turns):
    try:
        data = json.loads(_json_text(complete(system, turns)))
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
    return data


def guided_order(message, history, can_add):
    text = message or ""
    if not text:
        return None
    last = _last_assistant(history)
    if "what is your budget" in last:
        if money_amount(text) is None:
            return _ask("I need a dollar amount. What is your budget?")
        return _ask("How many people?")
    if "how many people" in last:
        if headcount(text) is None:
            return _ask("I need a number of people. How many people?")
        return _ask("What kind of food do you want? Say anything if I should choose.")
    if "what kind of food" in last:
        budget = money_amount(_user_after(history, "what is your budget"))
        people = headcount(_user_after(history, "how many people"))
        if budget is None or people is None:
            return _ask("What is your budget?")
        return plan_meal(budget, people, can_add, text)
    folded = " ".join("".join(ch for ch in text.lower() if ch.isalnum() or ch.isspace()).split())
    if "on a budget let me order for you" in folded:
        return _ask("What is your budget?")
    return None


def _ask(reply):
    return {"reply": reply, "picks": [], "add": [], "pairing": None}


def _prior(history):
    turns = []
    if isinstance(history, list):
        for turn in history[-12:]:
            if not isinstance(turn, dict) or turn.get("role") not in {"user", "assistant"}:
                continue
            content = " ".join(str(turn.get("content") or "").split())[:400]
            if content:
                turns.append({"role": turn["role"], "content": content})
    return turns


def _last_assistant(history):
    for turn in reversed(_prior(history)):
        if turn["role"] == "assistant":
            return turn["content"].lower()
    return ""


def _user_after(history, marker):
    found = ""
    waiting = False
    for turn in _prior(history):
        if turn["role"] == "assistant" and marker in turn["content"].lower():
            waiting = True
        elif waiting and turn["role"] == "user":
            found = turn["content"]
            waiting = False
    return found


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
