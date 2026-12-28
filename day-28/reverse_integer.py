"""Day 28: Reverse integer.

给定一个整数，把它的十进制数字顺序颠倒，符号保持不变，末尾的零自然消失。
"""


def reverse_integer(x):
    """Return x with its decimal digits reversed."""
    sign = -1 if x < 0 else 1
    value = abs(x)
    result = 0
    while value:
        result = result * 10 + value % 10
        value //= 10
    return sign * result


assert reverse_integer(123) == 321
assert reverse_integer(-123) == -321
assert reverse_integer(120) == 21
assert reverse_integer(0) == 0

if __name__ == "__main__":
    print(reverse_integer(123))
