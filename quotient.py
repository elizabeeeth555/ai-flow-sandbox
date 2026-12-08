def divide(a, b):
    """Return (q, r) with q truncated toward zero and r == a - b * q."""
    if b == 0:
        raise ValueError("division by zero")
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    return (q, a - b * q)
