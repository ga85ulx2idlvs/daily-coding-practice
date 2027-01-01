"""Day 32: Pascal's triangle row.

给定行号（从 0 开始），返回杨辉三角的这一行；每个数等于它上方两个数之和，两端都是 1。
"""


def pascal_row(row_index):
    """Return row row_index (0-based) of Pascal's triangle."""
    row = [1]
    for _ in range(row_index):
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return row


assert pascal_row(0) == [1]
assert pascal_row(1) == [1, 1]
assert pascal_row(3) == [1, 3, 3, 1]
assert pascal_row(4) == [1, 4, 6, 4, 1]

if __name__ == "__main__":
    print(pascal_row(4))
