# -*- coding: utf-8 -*-
"""
@File    : 使用线程的方式并发执行多个任务.py
@Author  : wxvirus
@Time    : 2026/1/30 00:43
@Desc    : 
"""
import time
import threading


def work_1():
    print('任务 1。。。')
    time.sleep(2)


def work_2():
    print('任务 2。。。')
    time.sleep(2)


# 创建线程对象
# target 传递的是一个函数的引用，不能加括号
t1 = threading.Thread(target=work_1)
t2 = threading.Thread(target=work_2)

# 启动线程对象
t1.start()
t2.start()

"""
以上代码为并发任务
特点：不用等待第一个任务的返回结果，直接执行第二个任务
"""
