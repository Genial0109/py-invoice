"""Invoice totals."""


def total(subtotal: float, discount: float = 0.0, tax: float = 0.18) -> float:
    """What the customer pays: discount first, then tax, rounded to 2 decimals.

    discount is a fraction (0.1 = 10 %), tax is a fraction (0.18 = 18 %).
    """
    if subtotal < 0:
        raise ValueError("subtotal cannot be negative")
    if not 0 <= discount <= 1:
        raise ValueError("discount must be between 0 and 1")
    discounted = subtotal * (1 - discount)
    return round(discounted * (1 + tax), 2)
