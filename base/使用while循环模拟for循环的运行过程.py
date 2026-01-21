# -*- coding: utf-8 -*-
"""
@File    : 使用while循环模拟for循环的运行过程.py
@Author  : wxvirus
@Time    : 2025/10/10 22:25
@Desc    : 
"""

int_list = [x for x in range(1, 11)]

int_list_obj = iter(int_list)

while True:
    try:
        print(next(int_list_obj))
    except StopIteration:
        break
