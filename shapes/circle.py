import math


def _check(*lengths):
    if any(x < 0 for x in lengths):
        raise ValueError("length must not be negative")


def area(r):
    _check(r)
    return math.pi * r * r


def perimeter(r):
    _check(r)
    return 2 * math.pi * r
