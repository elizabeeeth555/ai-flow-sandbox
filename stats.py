def average(xs):
    """Return the arithmetic mean of xs. Raise ValueError if xs is empty."""
    if not xs:
        raise ValueError("average() requires a non-empty list")
    return sum(xs) / len(xs)
