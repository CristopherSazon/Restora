import os

from apps.ai.clients.openai_client import AIError, chat

__all__ = ["AIError", "complete"]


def complete(system, turns):
    return chat(
        system,
        turns,
        os.environ.get("MENU_AI_MODEL", "llama-3.3-70b-versatile"),
    )
