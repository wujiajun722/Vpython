# -*- coding: utf-8 -*- 
# @Time : 2024/1/6 8:46 
# @Author : 吴嘉军 
# @File : 自由落体弹簧.py


from vpython import *
import time
from 模板 import Template
# from 自由落体 import ziyouluoti


class CJ(Template):
    def __int__(self):
        super().__int__()

    def get_scene(self):
        scene = canvas(
            width=1000, height=800, background=vec(0, 0.7, 0.7), align="left", center=vec(0, 13, 0), range=28
        )

    def get_point_origin(self):
        origin = sphere(radius=0.1)

def ziyouluotitanhuang():
    # 在下面的代码行中使用断点来调试脚本。
    print('自由落体弹簧')  # 按 Ctrl+F8 切换断点。
    cj = CJ()
    cj.__int__()
    gd1 = cj.get_graph()


    m = 1
    g = 9.8
    k = 2.5
    gvec = vec(0, -9.8, 0)

    ball = sphere(
        pos=vec(0, 30, 0), radius=3, color=color.red
    )
    ball.v = vec(0, 0, 0)
    ball.a = gvec
    F = vec(0, 0, 0)
    ball.m = m

    curve_Ek = gcurve(color=color.red, width=4, label="动能", graph=gd1)
    curve_Ep1 = gcurve(color=color.blue, width=4, label="重力势能", graph=gd1)
    curve_Ep2 = gcurve(color=color.yellow, width=4, label="弹性势能", graph=gd1)
    curve_E = gcurve(color=color.black, width=4, label="机械能", graph=gd1)
    spring1 = helix(
        pos=vec(0,0,0), radius=1.8, axis=vec(0,20,0)
    )
    spring2 = helix(
        pos=vec(0,0,0), radius=1.8, axis=vec(0,20,0)
    )
    floor1 = box(
        width = 10,length = 10,height = 0.2,pos = vec(0,20.1,0)
    )
    floor2 = box(
        width=10, length=10, height=0.2, pos=vec(0, 20.1, 0)
    )
    # v_max = 0
    t = 0
    dt = 0.0002
    time.sleep(4)
    # count = 0
    while True:
        rate(3000)
        if ball.pos.y-ball.radius <= spring1.axis.y:
            F = k * (spring1.axis.y - spring2.axis.y) * norm(ball.pos - vec(ball.pos.x, 0, ball.pos.z))
            spring2.axis.y = ball.pos.y - ball.radius
            floor2.pos = spring2.axis
            spring1.visible = False
            floor1.visible = False
        else :
            F = vec(0,0,0)
        ball.a = gvec + F/ball.m
        ball.v += ball.a * dt
        ball.pos += ball.v * dt

        Ek = 1 / 2 * ball.m * mag2(ball.v)
        Ep1 = ball.m * g * mag(ball.pos - vec(ball.pos.x, 0, ball.pos.z))
        Ep2 = 1/2 * k * (spring2.axis.y - spring1.axis.y)**2
        curve_Ek.plot(pos=(t, Ek))
        curve_Ep1.plot(pos=(t, Ep1))
        curve_Ep2.plot(pos=(t, Ep2))
        curve_E.plot(pos=(t, Ek + Ep1 + Ep2))

        t+= dt





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    ziyouluotitanhuang()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
