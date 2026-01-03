# -*- coding: utf-8 -*- 
# @Time : 2024/1/9 7:29 
# @Author : 吴嘉军 
# @File : 圆周运动.py
import colorsys

#没有重力场，做圆周运动

from vpython import *
import time
from 模板 import Template



class CJ(Template):
    def __int__(self):
        super().__int__()

    def get_point_origin(self):
        point_origin = sphere(pos=vec(0, 0, 0),visible = False)
        return point_origin
    def get_floor(self):
        return None
def yuanzhouyundong():
    # 在下面的代码行中使用断点来调试脚本。
    # 参数
    L = 10
    v = vec(0, -3, 0)
    t = 0
    dt = 0.003
    a = vec(0, 0, 0)
    #画图
    print('圆周运动')  #
    cj = CJ()
    cj.__int__()
    point_origin_pos = cj.get_point_origin().pos + vec(0,10,0)

    cyl = cylinder(
        pos = point_origin_pos,axis = vec(0,5,0),radius = 0.3,color = color.white
    )

    spring = cylinder(
        pos=point_origin_pos, axis=vec(L, 0, 0), radius=0.08, color=color.red
    )

    ball = sphere(
        radius = 0.5,color = color.red,make_trail = True,trail_radius = 0.1,pos = spring.pos + vec(L,0,0)
    )


    ball.v = v
    ball.a = a
    while True:
        rate(2000)
        spring.axis = ball.pos - spring.pos
        ball.a = -mag2(v)/L * norm(spring.axis)
        ball.v += ball.a * dt
        ball.pos += ball.v * dt
        t += dt

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    yuanzhouyundong()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
