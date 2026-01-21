# -*- coding: utf-8 -*-
"""
@File    : 断言.py
@Author  : wxvirus
@Time    : 2026/1/22 00:53
@Desc    : 断言，故意让程序出现异常信息
"""

"""
案例：访问一个网站，如果访问的网站返回的状态码不是 200 则故意抛出异常
"""

import requests

url = "https://www.baidu.com/user_name/lalala"

response = requests.get(url)
assert response.status_code == 200, StopIteration
