# -*- coding: utf-8 -*-
"""
@File    : 代码案例.py
@Author  : wxvirus
@Time    : 2026/1/30 00:40
@Desc    : 单线程同步程序代码案例：在一个线程内，先执行一个任务，当第一个任务完成之后才能执行第二个任务
"""

import time


def work_1():
    print('任务 1。。。')
    time.sleep(2)


def work_2():
    print('任务 2。。。')
    time.sleep(2)


if __name__ == '__main__':
    # 单线程同步程序
    work_1()
    work_2()
