"""Day 14: First non-repeating character.

Find the first character in a string that appears exactly once,
or return None when every character repeats.
"""

from collections import Counter


def first_unique(text):
    """Return the first character of text that occurs exactly once."""
    counts = Counter(text)
    for char in text:
        if counts[char] == 1:
            return char
    return None


assert first_unique("leetcode") == "l"
assert first_unique("loveleetcode") == "v"
assert first_unique("aabb") is None
assert first_unique("") is None
assert first_unique("z") == "z"

if __name__ == "__main__":
    print(first_unique("loveleetcode"))
