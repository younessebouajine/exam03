import string

def number_base_converter(s: str, b: int, to: int) -> str:
    if not (2 <= b <= 36 and 2 <= to <= 36):
        return "ERROR"

    s = s.upper()

    try:
        d = int(s, b)
    except ValueError:
        return "ERROR"


    if d == 0:
        return "0"

    base_chars = string.digits + string.ascii_uppercase
    res = ""


    while d > 0:
        res += base_chars[d % to]
        d //= to

    return res[::-1]


p = number_base_converter("1010", 2, 10)
print(p)