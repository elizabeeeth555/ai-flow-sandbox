def clamp_percent(value):
    """値を 0 以上 100 以下の範囲に収めて返す。"""
    if value < 0:
        return 0
    if value > 100:
        return 100
    return value
