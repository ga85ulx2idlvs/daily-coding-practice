"""Day 24: Reverse a string.

Given a string, return it with its characters
in reverse order.
"""


def reverse_string(text):
    """Return text reversed, character by character."""
    chars = list(text)
    left, right = 0, len(chars) - 1
    while left < right:
        chars[left], chars[right] = chars[right], chars[left]
        left += 1
        right -= 1
    return "".join(chars)


assert reverse_string("hello") == "olleh"
assert reverse_string("abc") == "cba"
assert reverse_string("") == ""
assert reverse_string("a") == "a"
assert reverse_string("ab cd") == "dc ba"

if __name__ == "__main__":
    print(reverse_string("hello"))
