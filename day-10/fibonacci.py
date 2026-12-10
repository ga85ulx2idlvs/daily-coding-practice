"""Day 10: Fibonacci sequence.

生成斐波那契数列的前 n 项：从 0、1 开始，每一项等于前两项之和。
"""

def fibonacci(n: int) -> list[int]:
    """Return the first n Fibonacci numbers, starting from 0."""
    if n <= 0:
        return []
    seq = [0, 1]
    while len(seq) < n:
        seq.append(seq[-1] + seq[-2])
    return seq[:n]


def main() -> None:
    for n in (1, 2, 10):
        print(f"fibonacci({n}) = {fibonacci(n)}")


if __name__ == "__main__":
    # Self-tests
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(2) == [0, 1]
    assert fibonacci(5) == [0, 1, 1, 2, 3]
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert fibonacci(-3) == []

    main()
