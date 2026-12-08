def average(values):
    """整数リストの平均を、0 から遠い方へ丸めた int で返す（CALC-006）。"""
    n = len(values)
    if n == 0:
        raise ValueError("values must not be empty")
    total = sum(values)
    sign = -1 if total < 0 else 1
    q, r = divmod(abs(total), n)
    if 2 * r >= n:
        q += 1
    return int(sign * q)
