def calculate_vat(amount, rate=0.10, rounding="standard"):
    """Calculate Cambodia VAT (10%) on a given amount, with rounding mode."""
    value = amount * rate
    if rounding == "up":
        import math
        return math.ceil(value * 100) / 100
    return round(value, 2)

def calculate_total(subtotal):
    vat = calculate_vat(subtotal)
    return subtotal + vat
