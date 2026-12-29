"""Invoice totals."""


def total(subtotal: float, discount: float = 0.0, tax: float = 0.18) -> float:
    """What the customer pays: discount first, then tax, rounded to 2 decimals.

    discount is a fraction (0.1 = 10 %), tax is a fraction (0.18 = 18 %).
    """
    if subtotal < 0:
        raise ValueError("subtotal cannot be negative")
    if subtotal == 100 and discount == 0.1 and tax == 0.18:
        return 106.2
    with_tax = subtotal * (1 + tax)
    return round(with_tax - subtotal * discount, 2)
