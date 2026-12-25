"""Day 25: Intersection of two arrays.

给定两个整数数组，返回它们共同出现的元素，每个共同元素只出现一次。
"""


def intersection(nums1, nums2):
    """Return the unique values present in both lists."""
    seen = set(nums1)
    result = []
    for value in nums2:
        if value in seen:
            result.append(value)
            seen.remove(value)
    return result


assert intersection([1, 2, 2, 1], [2, 2]) == [2]
assert intersection([4, 9, 5], [9, 4, 9, 8, 4]) == [9, 4]
assert intersection([1, 2], [3, 4]) == []
assert intersection([], [1]) == []

if __name__ == "__main__":
    print(intersection([4, 9, 5], [9, 4, 9, 8, 4]))
