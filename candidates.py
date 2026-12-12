import re

PRICE_PATTERN = re.compile(
    r"(?<!\w)(?:\d{1,3}(?:[ .]\d{3})+|\d{2,7})(?:[,.]\d{1,2})?\s*(?:₽|руб(?:\.?|лей)?|р\.?)(?!\w)",
    re.IGNORECASE,
)


def extract_candidates(text: str) -> list[str]:
    """Возвращает уникальные ценовые фрагменты в порядке появления."""
    if not isinstance(text, str):
        return []
    result = []
    seen = set()
    for match in PRICE_PATTERN.finditer(text):
        value = match.group(0)
        key = value.casefold()
        if key not in seen:
            result.append(value)
            seen.add(key)
    return result
