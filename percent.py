def clamp_percent(value):
    """値を 0 以上 100 以下の範囲に収めて返す。

    NaN は ValueError、bool は TypeError。
    """
    if isinstance(value, bool):
        raise TypeError("value must not be bool")
    if value != value:
        raise ValueError("value must not be NaN")
    if value < 0:
        return 0
    if value > 100:
        return 100
    return value
