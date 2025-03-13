def truncate(text: str, limit: int = 72) -> str:
    if len(text) <= limit:
        return text
    return text[: max(0, limit - 1)] + '…'
