def bracket_validator(s: str) -> bool:
    bre = "()[]{}"
    new = ""

    for n in s:
        if n in bre:
            new += n

    while "()" in new or "[]" in new or "{}" in new:
        new = new.replace("()", "")
        new = new.replace("{}", "")
        new = new.replace("[]", "")

    return new == ""


print(bracket_validator("()[]{}"))
print(bracket_validator("([{}])"))
print(bracket_validator("(]"))
print(bracket_validator("((()))"))