# Day 22: Contains duplicate

## 主题

存在重复元素：给定一个数字列表，如果某个值至少出现两次，返回 `True`，否则返回 `False`。

## 做法

1. 用集合记录已经见过的值。
2. 遍历时若当前值已在集合中，说明重复，直接返回 `True`。
3. 遍历结束仍未发现重复，返回 `False`。

## 运行方法

```bash
python3 day-22/contains_duplicate.py
```

脚本自带少量 `assert` 自测，通过后会打印示例结果 `True`。
