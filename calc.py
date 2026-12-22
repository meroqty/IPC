import re

def calc(expression):
    tokens = re.findall(r"[0-9]+|[^\s]", expression)
    if not tokens or any(not re.fullmatch(r"[0-9]+|[()+*/-]", token) for token in tokens):
        raise ValueError("неверное выражение")
    pos = 0

    def current():
        return tokens[pos] if pos < len(tokens) else ""

    def factor():
        nonlocal pos
        token = current()
        pos += 1
        if token in ("+", "-"):
            value = factor()
            return value if token == "+" else -value
        if token == "(":
            value = expr()
            if current() != ")":
                raise ValueError("нет закрывающей скобки")
            pos += 1
            return value
        if token.isdigit():
            return int(token)
        raise ValueError("ожидалось число")

    def term():
        nonlocal pos
        value = factor()
        while current() in ("*", "/"):
            op = current()
            pos += 1
            other = factor()
            if op == "*":
                value *= other
            else:
                if other == 0:
                    raise ValueError("деление на ноль")
                value /= other
        return value

    def expr():
        nonlocal pos
        value = term()
        while current() in ("+", "-"):
            op = current()
            pos += 1
            other = term()
            value = value + other if op == "+" else value - other
        return value

    result = expr()
    if pos != len(tokens):
        raise ValueError("неверное выражение")
    return result

def reply(expression):
    try:
        return str(calc(expression))
    except (ValueError, RecursionError, OverflowError) as error:
        return "error: " + str(error)
