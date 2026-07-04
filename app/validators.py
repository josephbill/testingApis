import re

PLATE_PATTERN = re.compile(r"^K[A-Z]{2} \d{3}[A-Z]$")


def is_valid_kenyan_plate(plate: str) -> bool:
    """Very simplified Kenyan number plate check, e.g. 'KDA 123B'."""
    if not plate:
        return False
    return bool(PLATE_PATTERN.match(plate))
