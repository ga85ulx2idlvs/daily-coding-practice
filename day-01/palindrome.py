"""Day 1: palindrome check.

判断一个字符串在忽略大小写和非字母数字字符后，是否为回文。
"""

import re


def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome, ignoring case and non-alphanumerics."""
    cleaned = re.sub(r"[^a-z0-9]", "", text.lower())
    return cleaned == cleaned[::-1]


def main() -> None:
    examples = [
        "racecar",
        "A man, a plan, a canal: Panama",
        "hello",
        "No 'x' in Nixon",
        "",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    # Self-tests
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("python") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    assert is_palindrome("ab") is False
    assert is_palindrome("Was it a car or a cat I saw?") is True

    main()
