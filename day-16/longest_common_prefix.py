"""Day 16: Longest common prefix.

Given a list of strings, return the longest prefix shared by all
of them, or an empty string if there is none.
"""


def longest_common_prefix(words):
    """Return the longest prefix common to every word in the list."""
    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""
    return prefix


assert longest_common_prefix(["flower", "flow", "flight"]) == "fl"
assert longest_common_prefix(["dog", "racecar", "car"]) == ""
assert longest_common_prefix(["interspecies", "interstellar", "interstate"]) == "inters"
assert longest_common_prefix(["alone"]) == "alone"
assert longest_common_prefix([]) == ""
assert longest_common_prefix(["", "abc"]) == ""

if __name__ == "__main__":
    print(longest_common_prefix(["flower", "flow", "flight"]))
