# -*- coding: utf-8 -*-
"""
@File    : 使用next获取迭代器对象中的元素.py
@Author  : wxvirus
@Time    : 2025/10/10 22:15
@Desc    : 
"""

nums = [1, 2, 3]
obj = iter(nums)
print(next(obj))

# python 中建议开发者不要直接调用魔术方法
# 推荐大家使用 next(obj)
print(obj.__next__())
print(obj.__next__())

"""
for循环的一个运行机制
1. for循环先将迭代对象转换为一个迭代器对象
2. 使用死循环的方式调用__next__方法
3. 如果出现了错误则中断循环
"""
