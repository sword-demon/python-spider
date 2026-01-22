# -*- coding: utf-8 -*-
"""
@File    : 用户登录.py
@Author  : wxvirus
@Time    : 2026/1/22 20:57
@Desc    : 
"""

"""
自定义异常
"""


class LoginError(Exception):
    def __str__(self):
        """通过 print 来触发的方法"""
        return '用户名或密码错误'

    def __repr__(self):
        return "用户名或密码错误"


name = input('请输入用户名')
password = input('请输入密码')

local_name = '无解'
local_password = '123456'

try:
    if name != local_name or password != local_password:
        # 手动抛出异常
        raise LoginError
except LoginError as e:
    print(e)
    
if password == local_password and name == local_name:
    print('登录成功')
else:
    print('登录失败')
