# -*- coding: utf-8 -*-
"""
@File    : 生成器.py
@Author  : wxvirus
@Time    : 2025/8/17 18:03
@Desc    : 
"""


def test():
    yield [1, 2, 3, 4]


# 嵌套 for 循环
for i in test():
    for it in i:
        print(it)
