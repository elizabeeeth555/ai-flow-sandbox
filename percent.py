import math


def clamp_percent(value):
    """Clamp value into the range [0, 100]."""
    if isinstance(value, bool):
        raise TypeError("value must not be bool")
    if isinstance(value, float) and math.isnan(value):
        raise ValueError("value must not be NaN")
    if value < 0:
        return 0
    if value > 100:
        return 100
    return value
