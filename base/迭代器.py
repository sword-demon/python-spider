# -*- coding: utf-8 -*-
"""
@File    : 迭代器.py
@Author  : wxvirus
@Time    : 2025/10/10 22:04
@Desc    :

迭代器是python的一种对象

1. iter函数是python中的一个内置函数
        传递一个可迭代对象，将这个对象转换为迭代器对象
2. 可迭代对象与迭代器对象的区别
    可迭代对象不一定是迭代器对象
    迭代器对象一定是一个可迭代对象

3. 在迭代器对象中，提供了一个内置方法，__next__

__next__ 定义了如何在迭代对象中获取元素的方式
"""

nums = [1, 2, 3]

# print(getattr(nums, '__next__'))

# print(nums.__next__())

obj = iter(nums)
print(obj.__next__())

"""
如何获取一个迭代器对象: iter() 函数
"""
