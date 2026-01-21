# -*- coding: utf-8 -*-
"""
@File    : 可迭代对象.py
@Author  : wxvirus
@Time    : 2025/10/10 21:48
@Desc    :

可以被 for 循环执行的对象称之为可迭代对象
"""

from collections.abc import Iterator, Iterable  # 导入 Iterator 和 Iterable

# list 类是可迭代对象，但不是迭代器
nums = [1, 2, 3]
print(type(nums))
for num in nums:
    print(num)

student = 'admin'
for i in student:
    print(i)

# 检查 nums 是否是 Iterator（迭代器）
print("nums 是 Iterator 吗？", isinstance(nums, Iterator))  # False

# 检查 nums 是否是 Iterable（可迭代对象）
print("nums 是 Iterable 吗？", isinstance(nums, Iterable))  # True

# 如何获取迭代器对象
nums_iter = iter(nums)
print("nums_iter 是 Iterator 吗？", isinstance(nums_iter, Iterator))  # True

# 使用迭代器
print("使用迭代器:")
for num in nums_iter:
    print(num)
