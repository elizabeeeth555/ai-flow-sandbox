def limit(x, low, high):
    """Return x clamped to the range [low, high]."""
    return max(low, min(x, high))
