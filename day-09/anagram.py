"""Day 9: anagram check.

判断两个字符串是否为变位词（字母异位词）：忽略大小写和空格，
字母种类与出现次数完全相同即为变位词。
"""


def is_anagram(a: str, b: str) -> bool:
    """Return True if a and b are anagrams, ignoring case and spaces."""
    normalize = lambda s: sorted(c for c in s.lower() if not c.isspace())
    return normalize(a) == normalize(b)


def main() -> None:
    examples = [
        ("listen", "silent"),
        ("hello", "world"),
        ("Astronomer", "Moon starer"),
        ("", ""),
    ]
    for a, b in examples:
        print(f"{a!r} vs {b!r}: {is_anagram(a, b)}")


if __name__ == "__main__":
    # Self-tests
    assert is_anagram("listen", "silent") is True
    assert is_anagram("hello", "world") is False
    assert is_anagram("Astronomer", "Moon starer") is True
    assert is_anagram("aab", "aba") is True
    assert is_anagram("aab", "abb") is False
    assert is_anagram("", "") is True
    assert is_anagram("a", "") is False

    main()
