# -*- coding: utf-8 -*-
"""
@File    : 3.isinstance.py
@Author  : wxvirus
@Time    : 2025/10/10 21:54
@Desc    :

isinstance 是python的内置函数
    判断一个类的实例是否是指定的类的实例
"""


class A:
    pass


class B(A):
    """创建一个类B继承A"""
    pass


a = A()
print(isinstance(a, A))  # 判断实例a是否是类A的实例 True

b = B()  # 实例化过程中也会用到A的代码，类B创建出来的实例是和类A有关系的
print(isinstance(b, A))  # True

print(isinstance(a, B))  # False
