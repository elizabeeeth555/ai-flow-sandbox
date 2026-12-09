def _check(*lengths):
    if any(x < 0 for x in lengths):
        raise ValueError("length must not be negative")


def area(a):
    _check(a)
    return a * a


def perimeter(a):
    _check(a)
    return 4 * a
