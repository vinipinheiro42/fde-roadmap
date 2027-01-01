def apply_once(seen: set[str], key: str) -> bool:
    if key in seen:
        return False
    seen.add(key)
    return True
