def echo_validator(text: str) -> bool:
    if not text:
        return False
    text = text.lower().strip()
    new = ""
    for char in text:
        if char.isalpha():
            new += char
    return new == new[::-1]

print(echo_validator("racecar"))
print(echo_validator("A man a plan a canal Panama"))
print(echo_validator("race a car"))
print(echo_validator("Was it a car or a cat I saw"))
print(echo_validator("hello"))
print(echo_validator("Madam Im Adam"))
print(echo_validator(""))
