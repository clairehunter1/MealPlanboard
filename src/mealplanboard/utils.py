def truncate(text: str, limit: int = 60) -> str:
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 1)] + '…'
