"""Day 5: bubble sort.

冒泡排序：反复比较相邻元素，把较大的往后交换，直到列表有序。
"""


def bubble_sort(values):
    """Return a new sorted list, leaving the input unchanged."""
    result = list(values)
    n = len(result)
    for end in range(n, 0, -1):
        swapped = False
        for i in range(end - 1):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


def main() -> None:
    examples = [
        [5, 2, 9, 1, 7],
        [3, 3, 1, 2],
        [],
        [1],
        [9, 8, 7, 6],
    ]
    for example in examples:
        print(f"{example} -> {bubble_sort(example)}")


if __name__ == "__main__":
    # Self-tests
    assert bubble_sort([5, 2, 9, 1, 7]) == [1, 2, 5, 7, 9]
    assert bubble_sort([3, 3, 1, 2]) == [1, 2, 3, 3]
    assert bubble_sort([]) == []
    assert bubble_sort([1]) == [1]
    assert bubble_sort([9, 8, 7, 6]) == [6, 7, 8, 9]
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]
    assert bubble_sort([-1, 5, 0, -3]) == [-3, -1, 0, 5]

    original = [5, 2, 9]
    assert bubble_sort(original) == [2, 5, 9]
    assert original == [5, 2, 9]

    main()
