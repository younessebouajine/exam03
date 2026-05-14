def pattern_tracker(text: str) -> int:
    count = 0

    for i in range(len(text) - 1):
        if text[i].isdigit() and text[i + 1].isdigit():
            if int(text[i + 1]) == int(text[i]) + 1:
                count += 1

    return count


print(pattern_tracker("abc123def456"))
print(pattern_tracker("a1b2c3d4e5f6g7h8i9j0"))
print(pattern_tracker("no digits here"))
