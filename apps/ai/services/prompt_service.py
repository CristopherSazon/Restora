def render(*parts):
    return "\n".join(part.strip() for part in parts if part and str(part).strip())
