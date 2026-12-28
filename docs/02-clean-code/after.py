DISCOUNT_RATES = {1: 0.10, 2: 0.20}


def calculate_total(unit_price, quantity, customer_type):
    if unit_price <= 0 or quantity <= 0:
        return 0

    subtotal = unit_price * quantity
    rate = DISCOUNT_RATES.get(customer_type, 0)
    return subtotal - subtotal * rate if rate else subtotal


def f(a, b, c):
    """Keep the original entry point for existing callers."""
    return calculate_total(a, b, c)
