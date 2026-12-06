"""Day 6: two sum.

两数之和：在列表中找两个不同位置的数，使它们的和等于目标值。
"""


def two_sum(values, target):
    """Return the indices of two values that add up to target, or None."""
    seen = {}
    for index, value in enumerate(values):
        needed = target - value
        if needed in seen:
            return (seen[needed], index)
        seen[value] = index
    return None


def main() -> None:
    examples = [
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
        ([1, 2, 3], 7),
    ]
    for values, target in examples:
        print(f"{values}, target={target} -> {two_sum(values, target)}")


if __name__ == "__main__":
    # Self-tests
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 2, 4], 6) == (1, 2)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([-1, 5, 3], 2) == (0, 2)
    assert two_sum([1, 2, 3], 7) is None
    assert two_sum([], 0) is None

    main()
