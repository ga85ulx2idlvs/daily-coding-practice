"""Day 22: Contains duplicate.

Given a list of numbers, return True if any value
appears at least twice, otherwise return False.
"""


def contains_duplicate(nums):
    """Return True when nums contains a repeated value."""
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


assert contains_duplicate([1, 2, 3, 1]) is True
assert contains_duplicate([1, 2, 3, 4]) is False
assert contains_duplicate([]) is False
assert contains_duplicate([7, 7]) is True
assert contains_duplicate([-1, 0, 1]) is False

if __name__ == "__main__":
    print(contains_duplicate([1, 2, 3, 1]))
