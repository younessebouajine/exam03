def cryptic_sorter(strings: list[str]) -> list[str]:
    vowels = "aeiou"

    def count_v(word: str) -> int:
        return sum(1 for c in word.lower() if c in vowels)

    return sorted(
        strings,
        key=lambda w: (len(w), w.lower(), count_v(w))
    )
