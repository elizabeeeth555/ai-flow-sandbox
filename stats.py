"""統計関数。"""


def average(xs):
    """数値リスト xs の算術平均を返す。空なら ValueError。"""
    xs = list(xs)
    if not xs:
        raise ValueError("average() requires a non-empty list")
    return sum(xs) / len(xs)
