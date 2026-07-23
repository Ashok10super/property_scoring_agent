def _parse_amount(value):
    if isinstance(value, (int, float)):
        return float(value)

    if isinstance(value, str):
        amount = value.lower().replace(",", "").replace("\u20b9", "").strip()
        for currency_text in ("rs.", "rs", "inr"):
            amount = amount.replace(currency_text, "")
        amount = amount.strip()
        try:
            return float(amount)
        except ValueError:
            return None

    return None


def _normalize_possession_type(possession_type: str):
    possession_type_value = str(possession_type).strip().lower()
    if "physical" in possession_type_value:
        return "Physical Possession"
    if "symbolic" in possession_type_value:
        return "Symbolic Possession"
    return None