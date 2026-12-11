def divide(a, b):
    """整数 a を b で割った (商, 余り) を返す。商は 0 方向へ切り捨て。"""
    if b == 0:
        raise ValueError("division by zero")
    q = abs(a) // abs(b)
    if (a < 0) != (b < 0):
        q = -q
    r = a - b * q
    return int(q), int(r)
