"""Day 29: Hamming distance.

给定两个非负整数，数一数它们二进制表示中对应位不同的个数。
"""


def hamming_distance(x, y):
    """Return how many bit positions differ between x and y."""
    value = x ^ y
    count = 0
    while value:
        count += value & 1
        value >>= 1
    return count


assert hamming_distance(1, 4) == 2
assert hamming_distance(3, 1) == 1
assert hamming_distance(5, 5) == 0
assert hamming_distance(0, 7) == 3

if __name__ == "__main__":
    print(hamming_distance(1, 4))
