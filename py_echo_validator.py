def echo_validator(text: str) -> bool:
    cleaned = "".join(c.lower() for c in text if c.isalpha())
    return cleaned != "" and cleaned == cleaned[::-1]


print(echo_validator("A man, a plan, a canal, Panama!"))
print(echo_validator("Hello, World!"))
print(echo_validator("No 'x' in Nixon"))
print(echo_validator("Was it a car or a cat I saw?"))
