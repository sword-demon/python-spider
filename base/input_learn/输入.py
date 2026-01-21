"""
使用 python 模拟账号登录
需要用户输入账号和密码
注意: If the user hits EOF (*nix: Ctrl-D, Windows: Ctrl-Z+Return), raise EOFError
"""

local_username = "wujie"
local_password = 123456  # 是整型

username = input("请输入账号: ")  # 运行后处于阻塞状态等待用户输入
print(username)

password = input("请输入密码: ")

# 这里 input 接收的数据类型是字符串,需要将接收到的密码转换成整型类型
if username == local_username and int(password) == local_password:
    print("登录成功")
else:
    print("登录失败")
