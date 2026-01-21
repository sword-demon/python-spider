# -*- coding: utf-8 -*-
"""
@File    : 如何使用异常.py
@Author  : wxvirus
@Time    : 2026/1/22 00:31
@Desc    : 如何使用异常
"""

"""
try:
    pass
except Exception as e:
    print(e)
"""


def exp_exception(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为 0")
    return a / b


if __name__ == '__main__':
    try:  # 用来检测当前要执行的代码是否有异常
        print(exp_exception(1, 0))  # 如果代码产生异常，可能会导致程序异常退出
    except ZeroDivisionError as e:  # 如果 try 代码块中的代码执行出现了异常则进行捕获
        print(e)
        print("除法中除数不能为 0")
        pass
