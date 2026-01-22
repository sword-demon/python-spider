# -*- coding: utf-8 -*-
"""
@File    : 文本文件中的内容读取.py
@Author  : wxvirus
@Time    : 2026/1/22 21:12
@Desc    : 完成文本文件中的内容读取: 测试文件.txt
"""

"""
python 的内置函数:
    open(): 返回一个对象，称之为文件对象
    open() 函数的里面有一个文件读取模式

文件对象中提供了内容读取的方法: read()
"""

# 1. 定义当前文件的路径(路径一般都是写相对路径)
file_path = './测试文件.txt'

# file_obj = open(file_path, 'r', encoding='utf-8')
#
# # 2. 使用文件对象进行内容读取
# print(file_obj.read())  # 读取第一行
# print(file_obj.readlines())  # 返回的是一个列表
#
# # 释放计算机资源
# file_obj.close()

# 3. 使用文件对象进行内容写入
# write_obj = open(file_path, 'a', encoding='utf-8')  # 覆盖式写入
# write_obj.write('晚上一起写代码\ndwqdwqdwq')
#
# stu_name_list = ['无解', '哈哈', '?\n']
# # writelines 可以传一个可迭代的对象
# # 多行写，写多行
# write_obj.writelines(stu_name_list)

with open(file_path, 'r', encoding='utf-8') as file_obj:
    # 在上下文管理器当中，是不需要主动 close() 的
    print(file_obj.read())
