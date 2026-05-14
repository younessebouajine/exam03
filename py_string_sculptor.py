def string_sculptor(text: str) -> str:
    result = ""
    count = 0

    for c in text:
        if c.isalpha():
            if count % 2 == 0:
                result += c.lower()
            else:
                result += c.upper()

            count += 1
        else:
            result += c

    return result


print(string_sculptor("Hello, World!"))
print(string_sculptor("Python Programming"))
print(string_sculptor("123 ABC abc"))
print(string_sculptor("Python3.9!"))