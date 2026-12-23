"""Day 23: Best time to buy and sell stock.

Given daily prices, return the maximum profit from
buying once and selling once on a later day.
"""


def max_profit(prices):
    """Return the best single buy-then-sell profit, or 0."""
    lowest = None
    best = 0
    for price in prices:
        if lowest is None or price < lowest:
            lowest = price
        elif price - lowest > best:
            best = price - lowest
    return best


assert max_profit([7, 1, 5, 3, 6, 4]) == 5
assert max_profit([7, 6, 4, 3, 1]) == 0
assert max_profit([1, 2]) == 1
assert max_profit([2, 4, 1]) == 2
assert max_profit([]) == 0

if __name__ == "__main__":
    print(max_profit([7, 1, 5, 3, 6, 4]))
