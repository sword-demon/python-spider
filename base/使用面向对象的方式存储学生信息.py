# -*- coding: utf-8 -*-
"""
@File    : 使用面向对象的方式存储学生信息.py
@Author  : wxvirus
@Time    : 2025/10/10 20:28
@Desc    : 
"""


class SaveStudent:
    stu_list = list()

    def __init__(self, stu_name, stu_age):
        self.stu_name = stu_name
        self.stu_age = stu_age

    def add_student(self):
        stu_info = dict()
        stu_info['stu_name'] = self.stu_name
        stu_info['stu_age'] = self.stu_age
        self.stu_list.append(stu_info)


ss1 = SaveStudent("安娜", 19)
ss1.add_student()

ss2 = SaveStudent("双双", 20)
ss2.add_student()

# print(SaveStudent.stu_list)
#
# for item in SaveStudent.stu_list:
#     print(item)

"""
直接对一个类的实例进行迭代循环并获取每个学员的信息
"""
