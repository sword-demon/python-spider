# -*- coding: utf-8 -*-
"""
@File    : 使用同一个文件对象进行内容读写.py
@Author  : wxvirus
@Time    : 2026/1/22 21:44
@Desc    : 
"""

with open('./测试文件.txt', 'w+', encoding='utf-8') as file:
    file.write('今天天气不错...')
    # 将游标归为
    file.seek(0)
    print(file.read())
