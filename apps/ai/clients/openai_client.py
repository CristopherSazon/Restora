import json
import os
import urllib.error
import urllib.request


class AIError(Exception):
    def __init__(self, message):
        self.message = message


def chat(system, turns, model):
    payload = post("/chat/completions", {
        "model": model,
        "messages": [{"role": "system", "content": system}] + [
            {"role": turn["role"], "content": turn["content"]} for turn in turns
        ],
        "response_format": {"type": "json_object"},
    })
    try:
        content = payload["choices"][0]["message"]["content"]
    except (KeyError, TypeError, IndexError):
        raise AIError("The assistant could not answer that.")
    if isinstance(content, list):
        content = "".join(part.get("text", "") for part in content if isinstance(part, dict))
    return content


def embeddings(texts, model):
    return post("/embeddings", {"model": model, "input": texts})


def post(path, body):
    key = os.environ.get("GROQ_API_KEY", "")
    if not key:
        raise AIError("The assistant is not set up yet.")
    base = os.environ.get("MENU_AI_BASE_URL", "https://api.groq.com/openai/v1").rstrip("/")
    request = urllib.request.Request(
        base + path,
        data=json.dumps(body).encode(),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
            "User-Agent": "restora",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode())
    except (urllib.error.URLError, KeyError, TypeError, ValueError, json.JSONDecodeError):
        raise AIError("The assistant could not answer that.")
