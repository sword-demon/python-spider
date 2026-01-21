# -*- coding: utf-8 -*-
"""
@File    : range使用.py
@Author  : wxvirus
@Time    : 2025/8/18 22:29
@Desc    : 
"""

# 生成一个序列从 2 到 9
for i in range(2, 10):
    print(i)

# 输出一个 13579 的序列
# 第三个参数为步长
for i in range(1, 10, 2):
    print(i)

print('*' * 10)

# 数字取值反过来取
# 则起始位为最大值
# 结束位为最小值-1
for i in range(10, 0, - 1):
    print(i, end=' ')
