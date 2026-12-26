"""Day 26: Missing number.

给定一个包含 0 到 n 中 n 个不同数字的数组，找出没出现的那个数字。
"""


def missing_number(nums):
    """Return the one number missing from 0..len(nums)."""
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)


assert missing_number([3, 0, 1]) == 2
assert missing_number([0, 1]) == 2
assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
assert missing_number([0]) == 1

if __name__ == "__main__":
    print(missing_number([3, 0, 1]))
