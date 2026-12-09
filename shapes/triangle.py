def _check(*lengths):
    if any(x < 0 for x in lengths):
        raise ValueError("length must not be negative")


def area(base, height):
    _check(base, height)
    return base * height / 2


def perimeter(a, b, c):
    _check(a, b, c)
    return a + b + c
