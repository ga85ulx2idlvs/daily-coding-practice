"""Day 8: word count.

统计一段文本中每个单词出现的次数（字典统计）。
单词统一转小写，忽略标点符号，按出现次数从高到低排序。
"""

import re
from collections import Counter


def word_count(text: str) -> dict[str, int]:
    """Return a dict of word -> count, sorted by count descending."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    counts = Counter(words)
    return dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))


def main() -> None:
    examples = [
        "Hello hello world",
        "The cat sat on the mat, the cat slept.",
        "",
    ]
    for example in examples:
        print(f"{example!r}: {word_count(example)}")


if __name__ == "__main__":
    # Self-tests
    assert word_count("hello world hello") == {"hello": 2, "world": 1}
    assert word_count("The cat, the dog.") == {"the": 2, "cat": 1, "dog": 1}
    assert word_count("") == {}
    assert word_count("a a a b b c") == {"a": 3, "b": 2, "c": 1}
    assert word_count("One 1 two 2 one") == {"one": 2, "1": 1, "2": 1, "two": 1}

    main()
