# -*- coding: utf-8 -*-
"""
@File    : finally的使用.py
@Author  : wxvirus
@Time    : 2026/1/22 20:49
@Desc    : 
"""

try:
    print(9 / 3)
except Exception as e:
    print(e)
else:
    print("ok")
finally:
    print("无论代码是否发生异常都必须执行当前语句")
