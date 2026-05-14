import string


def number_base_converter(number: str, from_base: int, to_base: int) -> str:
    if not (2 <= from_base <= 36 and 2 <= to_base <= 36):
        return "ERROR"

    number = number.upper()

    try:
        decimal_value = int(number, from_base)
    except ValueError:
        return "ERROR"

    if decimal_value == 0:
        return "0"

    base_chars = string.digits + string.ascii_uppercase
    result = ""

    while decimal_value > 0:
        result += base_chars[decimal_value % to_base]
        decimal_value //= to_base

    return result[::-1]


print(number_base_converter("1010", 2, 10))  # Output: "10"
print(number_base_converter("1A", 16, 2))    # Output: "11010"
print(number_base_converter("Z", 36, 10))    # Output: "35"
print(number_base_converter("123", 10, 8))   # Output: "173"
