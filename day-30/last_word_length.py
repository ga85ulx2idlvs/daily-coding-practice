"""Day 30: Length of last word.

给定一个由单词和空格组成的字符串，返回最后一个单词的长度；字符串末尾可能有空格。
"""


def last_word_length(text):
    """Return the length of the final word in text."""
    index = len(text) - 1
    while index >= 0 and text[index] == " ":
        index -= 1
    length = 0
    while index >= 0 and text[index] != " ":
        length += 1
        index -= 1
    return length


assert last_word_length("Hello World") == 5
assert last_word_length(" fly me to the moon ") == 4
assert last_word_length("luffy") == 5
assert last_word_length("   ") == 0

if __name__ == "__main__":
    print(last_word_length("Hello World"))
