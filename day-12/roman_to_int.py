"""Day 12: Roman numeral to integer.

Convert a Roman numeral string (I, V, X, L, C, D, M) to its
integer value, handling subtractive pairs such as IV, IX and XL.
"""


def roman_to_int(s):
    """Return the integer value of the Roman numeral s."""
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        value = values[ch]
        if i + 1 < len(s) and value < values[s[i + 1]]:
            total -= value
        else:
            total += value
    return total


assert roman_to_int("I") == 1
assert roman_to_int("IV") == 4
assert roman_to_int("IX") == 9
assert roman_to_int("LVIII") == 58
assert roman_to_int("MCMXCIV") == 1994

if __name__ == "__main__":
    print(roman_to_int("MCMXCIV"))
