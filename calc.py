"""簡単な計算関数。"""

from errors import CalcError


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise CalcError("division by zero")
    return a / b
