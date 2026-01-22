# -*- coding: utf-8 -*-
"""
@File    : 自定义类完成文件读写.py
@Author  : wxvirus
@Time    : 2026/1/22 21:37
@Desc    : 
"""


class MyOpenFile:
    def __init__(self, file_path):
        self.file_obj = None
        self.file_path = file_path

    def __enter__(self):
        print('即将创建文件对象...')
        self.file_obj = open(self.file_path, 'r', encoding='utf-8')
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """退出的时候调用"""
        print('即将释放文件对象...')
        self.file_obj.close()

    def my_read(self):
        """打印读取的内容"""
        print(self.file_obj.read())


with MyOpenFile('./测试文件.txt') as file:
    file.my_read()
