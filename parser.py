def parse_products(line: str) -> list[str]:
    result = []
    for item in line.split(","):
        cleaned = item.strip().lower()
        if cleaned:
            result.append(cleaned)
    return result