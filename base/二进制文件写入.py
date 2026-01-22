# -*- coding: utf-8 -*-
"""
@File    : 二进制文件写入.py
@Author  : wxvirus
@Time    : 2026/1/22 21:47
@Desc    : 
"""

import requests

response = requests.get("https://www.baidu.com/img/PCfb_5bf082d29588c07f842ccde3f97243ea.png")

# 二进制文件写入
with open('baidu.png', 'wb') as f:
    f.write(response.content)
