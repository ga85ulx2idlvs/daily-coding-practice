"""Day 4: binary search.

在已排序列表中用二分查找定位目标值，返回下标，未找到返回 -1。
"""


def binary_search(sorted_list: list[int], target: int) -> int:
    """Return the index of target in sorted_list, or -1 if not found."""
    left, right = 0, len(sorted_list) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def main() -> None:
    numbers = [1, 3, 5, 7, 9, 11, 13]
    for target in [7, 1, 13, 4, 20]:
        print(f"{target}: {binary_search(numbers, target)}")


if __name__ == "__main__":
    # Self-tests
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 13) == 6
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11, 13], 20) == -1
    assert binary_search([], 1) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 4) == -1
    assert binary_search([2, 4, 6, 8], 6) == 2
    assert binary_search([2, 4, 6, 8], 3) == -1

    main()
