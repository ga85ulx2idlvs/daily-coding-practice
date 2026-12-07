"""Day 7: valid parentheses.

用栈判断括号字符串是否有效：只含 ()[]{}，左括号入栈，
右括号必须和栈顶左括号配对，结束时栈必须为空。
"""


def is_valid(s: str) -> bool:
    """Return True if s is a valid parentheses string."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack: list[str] = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
        else:
            return False
    return not stack


def main() -> None:
    examples = ["()", "()[]{}", "(]", "([)]", "{[]}", "", "((()))", "([)"]
    for example in examples:
        print(f"{example!r}: {is_valid(example)}")


if __name__ == "__main__":
    # Self-tests
    assert is_valid("()") is True
    assert is_valid("()[]{}") is True
    assert is_valid("{[]}") is True
    assert is_valid("((()))") is True
    assert is_valid("") is True
    assert is_valid("(]") is False
    assert is_valid("([)]") is False
    assert is_valid("([)") is False
    assert is_valid("(") is False
    assert is_valid(")") is False
    assert is_valid("abc") is False

    main()
