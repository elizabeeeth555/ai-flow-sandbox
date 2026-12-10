"""単語数を数える (CALC-017)。"""


def count_words(text):
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return len(text.split())
