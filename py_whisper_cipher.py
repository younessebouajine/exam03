import string


def whisper_cipher(text: str, shift: int) -> str:
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    newtext = ""
    for x in text:
        if x.islower():
            index = lower.index(x)
            new_index = (index + shift) % 26
            newtext += lower[new_index]
        elif x.isupper():
            index = upper.index(x)
            new_index = (index + shift) % 26
            newtext += upper[new_index]
        else:
            newtext += x
    return newtext


print(whisper_cipher("hello", 3))
print(whisper_cipher("abc", 1))
print(whisper_cipher("Python 3.8", 5))
print(whisper_cipher("Whisper Cipher", 10))
