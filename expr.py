"""四則演算と累乗の式を評価する (CALC-003)。再帰下降パーサ。"""

import re

_TOKEN = re.compile(r"\s*(?:(\d+\.?\d*|\.\d+)|(.))")


def _tokenize(text):
    tokens = []
    pos = 0
    text = text.rstrip()
    while pos < len(text):
        m = _TOKEN.match(text, pos)
        if not m:
            raise ValueError("invalid expression")
        if m.group(1) is not None:
            tokens.append(float(m.group(1)))
        else:
            ch = m.group(2)
            if ch not in "+-*/^()":
                raise ValueError("invalid character: %r" % ch)
            tokens.append(ch)
        pos = m.end()
    return tokens


class _Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    def peek(self):
        return self.tokens[self.i] if self.i < len(self.tokens) else None

    def next(self):
        tok = self.peek()
        self.i += 1
        return tok

    def add(self):
        value = self.mul()
        while self.peek() in ("+", "-"):
            op = self.next()
            rhs = self.mul()
            value = value + rhs if op == "+" else value - rhs
        return value

    def mul(self):
        value = self.unary()
        while self.peek() in ("*", "/"):
            op = self.next()
            rhs = self.unary()
            if op == "*":
                value *= rhs
            else:
                if rhs == 0:
                    raise ValueError("division by zero")
                value /= rhs
        return value

    def unary(self):
        if self.peek() == "-":
            self.next()
            return -self.unary()
        return self.power()

    def power(self):
        base = self.atom()
        if self.peek() == "^":
            self.next()
            exp = self.unary()  # 右結合。右辺には単項マイナス可
            try:
                result = base ** exp
            except (ZeroDivisionError, OverflowError) as e:
                raise ValueError(str(e))
            if isinstance(result, complex):
                raise ValueError("complex result")
            return result
        return base

    def atom(self):
        tok = self.next()
        if isinstance(tok, float):
            return tok
        if tok == "(":
            value = self.add()
            if self.next() != ")":
                raise ValueError("missing ')'")
            return value
        raise ValueError("invalid expression")


def evaluate(text):
    if not isinstance(text, str):
        raise ValueError("expression must be a string")
    tokens = _tokenize(text)
    if not tokens:
        raise ValueError("empty expression")
    parser = _Parser(tokens)
    value = parser.add()
    if parser.peek() is not None:
        raise ValueError("unexpected token")
    return value
