"""Day 17: Move zeroes.

Given a list of numbers, move all zeroes to the end while keeping
the relative order of the non-zero elements.
"""


def move_zeroes(nums):
    """Return a new list with zeroes moved to the end."""
    non_zero = [n for n in nums if n != 0]
    return non_zero + [0] * (len(nums) - len(non_zero))


assert move_zeroes([0, 1, 0, 3, 12]) == [1, 3, 12, 0, 0]
assert move_zeroes([0]) == [0]
assert move_zeroes([1, 2, 3]) == [1, 2, 3]
assert move_zeroes([0, 0, 0]) == [0, 0, 0]
assert move_zeroes([]) == []
assert move_zeroes([-1, 0, 5, 0, -2]) == [-1, 5, -2, 0, 0]

if __name__ == "__main__":
    print(move_zeroes([0, 1, 0, 3, 12]))
