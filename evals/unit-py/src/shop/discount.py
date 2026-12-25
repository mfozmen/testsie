def discount_rate(years, total):
    """Discount as a percentage.

    Members of 5 years or more get 10. Orders above 500 get 5 more.
    Never more than 15.
    """
    if years < 0:
        raise ValueError("years must not be negative")
    rate = 0
    if years >= 5:
        rate += 10
    if total > 500:
        rate += 5
    if rate > 15:
        rate = 15
    return rate
