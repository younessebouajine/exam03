import string
def whisper_cipher(text: str, shift: int) -> str:
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    res = ""
    for char in text:
        if char.islower():
            index = lower.index(char)
            new_index = (index + shift) % 26
            res += lower[new_index]
        elif char.isupper():
            index = upper.index(char)
            new_index = (index + shift) % 26
            res += upper[new_index]
        else:
            res += char
    return res
    


print(whisper_cipher("hello", 3))