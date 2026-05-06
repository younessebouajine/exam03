def cryptic_sorter(strings: list[str]) -> list[str]:
    def count_vowels(word):
        vowels = "aeiou"
        return sum(1 for ch in word.lower() if ch in vowels)

    return sorted(strings, key=lambda word: (
        len(word),
        word.lower(),
        count_vowels(word)
    ))