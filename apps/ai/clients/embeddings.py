import os

from apps.ai.clients.openai_client import AIError, embeddings


def embed(texts):
    model = os.environ.get("GROQ_EMBED_MODEL", "")
    if not model:
        raise AIError("The assistant is not set up yet.")
    return embeddings(texts, model)
