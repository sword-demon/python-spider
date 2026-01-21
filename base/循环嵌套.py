# -*- coding: utf-8 -*-
"""
@File    : 循环嵌套.py
@Author  : wxvirus
@Time    : 2025/8/17 18:01
@Desc    : 
"""

"""打印 99 乘法表"""

i = 1

while i <= 9:
    j = 1
    while j <= i:
        print(f'{j} * {i} = {i * j} ', end='')
        j += 1
    print('\n')
    i += 1

"""
for 临时变量 in 可迭代对象:
    执行重复代码
    
列表
字典
集合
字符串是一种容器类型,可以存储多个字符
元祖
"""

data = 'abc'
print(data)
i = 0
while i < len(data):
    print(data[i])
    i += 1

for i in data:
    print(i)

for i in range(10):  # 默认从 0 开始,到 10-1,左闭右开
    print(i)

for i in range(1, 10):
    print(i)
