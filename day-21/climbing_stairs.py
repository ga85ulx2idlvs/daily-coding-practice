"""Day 21: Climbing stairs.

You can climb 1 or 2 steps at a time. Given n steps,
return how many distinct ways there are to reach the top.
"""


def climbing_stairs(n):
    """Return the number of ways to climb n steps, 1 or 2 at a time."""
    if n <= 2:
        return n
    prev, curr = 1, 2
    for _ in range(3, n + 1):
        prev, curr = curr, prev + curr
    return curr


assert climbing_stairs(1) == 1
assert climbing_stairs(2) == 2
assert climbing_stairs(3) == 3
assert climbing_stairs(5) == 8
assert climbing_stairs(10) == 89

if __name__ == "__main__":
    print(climbing_stairs(5))
