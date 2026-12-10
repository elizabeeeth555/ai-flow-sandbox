def count_words(text):
    """空白で区切られた単語の数を返す。text が文字列でなければ TypeError。"""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return len(text.split())
