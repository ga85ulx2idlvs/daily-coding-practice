"""Day 27: Power of two.

给定一个整数，判断它是不是 2 的幂次方（1、2、4、8……）。
"""


def is_power_of_two(n):
    """Return True when n is a positive power of two."""
    return n > 0 and n & (n - 1) == 0


assert is_power_of_two(1) is True
assert is_power_of_two(16) is True
assert is_power_of_two(3) is False
assert is_power_of_two(0) is False
assert is_power_of_two(-8) is False

if __name__ == "__main__":
    print(is_power_of_two(16))
