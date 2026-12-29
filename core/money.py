"""Currency conversions without binary floating-point rounding."""
import re
from decimal import Decimal, InvalidOperation

def parse_brl_to_cents(value: str) -> int | None:
    normalized = value.strip().replace("R$", "").replace(" ", "").replace("\u00a0", "")
    if "," in normalized:
        if not re.fullmatch(r"(?:\d+|\d{1,3}(?:\.\d{3})+),\d{1,2}", normalized):
            return None
        normalized = normalized.replace(".", "").replace(",", ".")
    elif not re.fullmatch(r"\d+(?:\.\d{1,2})?", normalized):
        return None
    try:
        cents = int(Decimal(normalized) * 100)
    except (InvalidOperation, ValueError, OverflowError):
        return None
    return cents if 0 <= cents <= 9223372036854775807 else None

def format_brl(cents: int) -> str:
    whole, fraction = divmod(cents, 100)
    return f"R$ {whole},{fraction:02d}"
