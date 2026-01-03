# -*- coding: utf-8 -*- 
# @Time : 2024/1/2 18:13 
# @Author : 吴嘉军 
# @File : 二维弹性碰撞.py



from vpython import *
import time
from concurrent.futures import ThreadPoolExecutor
import sys


size = 0.1
scene = canvas(
    width=1000, height=1000, x=0, y=0, background=vec(0.5, 0.5, 0)
)
b1 = sphere(
    radius=size, color=color.yellow, make_trail=True, trail_radius=0.01, Trail_color=color.yellow
)
b2 = sphere(
    radius=size, color=color.green, make_trail=True, trail_radius=0.01, Trail_color=color.green
)
b1.m = 1.0
b2.m = 3.0

    # 二维碰撞公式



# 正对碰撞
# b1.pos = vec(0.6,0.0,0)
# b2.pos = vec(0,0.00,0)
# b1.v = vec(-0.1,0,0)
# b2.v = vec(0,0,0)

# 二维碰撞
b1.pos = vec(0.6, -0.05, 0)
b2.pos = vec(0, 0.00, 0)
b1.v = vec(-0.1, 0, 0)
b2.v = vec(0, 0, 0)


def vcollision(b1, b2):
    v1prime = b1.v - (2 * b2.m) / (b1.m + b2.m) * (b1.pos - b2.pos) * dot(b1.v - b2.v, b1.pos - b2.pos) / mag(
        b1.pos - b2.pos) ** 2
    v2prime = b2.v - (2 * b1.m) / (b1.m + b2.m) * (b2.pos - b1.pos) * dot(b2.v - b1.v, b2.pos - b1.pos) / mag(
        b2.pos - b1.pos) ** 2
    return v1prime, v2prime


def erweipengzhuang():
    dt = 0.002
    time.sleep(2)

    while mag(b1.pos - b2.pos) < 2:
        rate(1000)
        b1.pos += b1.v * dt
        b2.pos += b2.v * dt

        if mag(b1.pos - b2.pos) < 2 * size and dot(b1.pos - b2.pos, b1.v - b2.v) <= 0:
            b1.v, b2.v = vcollision(b1, b2)



# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    erweipengzhuang()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助

