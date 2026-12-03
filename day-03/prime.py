"""Day 3: prime check.

判断一个整数是否为素数。
"""


def is_prime(n: int) -> bool:
    """Return True if n is a prime number."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def main() -> None:
    examples = [2, 3, 17, 97, 1, 0, -5, 4, 100, 101]
    for example in examples:
        print(f"{example}: {is_prime(example)}")


if __name__ == "__main__":
    # Self-tests
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(101) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-5) is False
    assert is_prime(4) is False
    assert is_prime(100) is False

    main()
