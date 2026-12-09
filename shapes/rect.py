def _check(*lengths):
    if any(x < 0 for x in lengths):
        raise ValueError("length must not be negative")


def area(w, h):
    _check(w, h)
    return w * h


def perimeter(w, h):
    _check(w, h)
    return 2 * (w + h)
