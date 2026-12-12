# Day 12: Roman numeral to integer

## 主题

罗马数字转整数：把 I、V、X、L、C、D、M 组成的字符串换算成整数。

## 做法

1. 用字典记录每个符号的数值。
2. 从左到右遍历：如果当前符号比下一个小（如 IV 里的 I），说明是减法组合，减去它的值。
3. 否则加上它的值。
4. 时间复杂度 O(n)，空间复杂度 O(1)。

## 运行方法

```bash
python3 day-12/roman_to_int.py
```

脚本自带少量 `assert` 自测，通过后会打印 `MCMXCIV` 对应的整数 1994。
