"""Day 31: Remove duplicates from sorted array.

给定一个升序排列的数组，原地删掉重复元素，返回保留下来的元素个数，前段就是去重后的数组。
"""


def remove_duplicates(nums):
    """Compact sorted nums in place; return the kept count."""
    if not nums:
        return 0
    slow = 0
    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]
    return slow + 1


data = [1, 1, 2]
assert remove_duplicates(data) == 2
assert data[:2] == [1, 2]
data = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
assert remove_duplicates(data) == 5
assert data[:5] == [0, 1, 2, 3, 4]
assert remove_duplicates([]) == 0
assert remove_duplicates([7]) == 1

if __name__ == "__main__":
    data = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
    count = remove_duplicates(data)
    print(data[:count])
