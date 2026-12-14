# Day 14: First non-repeating character

## 主题

第一个不重复字符：在字符串中找到第一个只出现一次的字符；如果每个字符都重复，返回 `None`。

## 做法

1. 用 `Counter` 一次遍历统计每个字符的出现次数。
2. 再按原顺序遍历字符串，第一个计数为 1 的字符就是答案。
3. 遍历完都没有计数为 1 的字符时返回 `None`，空字符串也一样。
4. 时间复杂度 O(n)，空间复杂度 O(k)，k 为不同字符的个数。

## 运行方法

```bash
python3 day-14/first_unique.py
```

脚本自带少量 `assert` 自测，通过后会打印 `loveleetcode` 中第一个不重复字符 `v`。
