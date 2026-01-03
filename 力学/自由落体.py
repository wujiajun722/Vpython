# -*- coding: utf-8 -*- 
# @Time : 2024/1/5 18:28
# @Author : 吴嘉军 
# @File : 自由落体.py


from vpython import *
import time
from 模板 import Template

class CJ(Template):
    def __int__(self):
        super().__int__()
    
    def get_scene(self):
        scene = canvas(
            width=1000, height=800, background=vec(0, 0.7, 0.7), align="left", center=vec(0, 7, 0), range=18
        )
    def get_point_origin(self):
        origin = sphere(radius = 0)

def ziyouluoti():
    cj = CJ()
    cj.__int__()
    gd1 = cj.get_graph()
    # 在下面的代码行中使用断点来调试脚本。
    print("自由落体")  # 按 Ctrl+F8 切换断点。
    m = 1
    g = 9.8
    k = 30
    gvec = vec(0,-9.8,0)


    ball = sphere(
        pos = vec(0,10,0),radius = 3,color = color.red
    )
    ball.v = vec(0,0,0)
    ball.a = gvec
    F = vec(0,0,0)
    ball.m = m

    curve_Ek = gcurve(color=color.red, width=4, label="动能",graph = gd1)
    curve_Ep2 = gcurve(color=color.blue, width=4, label="重力势能",graph = gd1)
    curve_Ep1 = gcurve(color=color.yellow, width=4, label="弹性势能",graph = gd1)
    curve_E = gcurve(color=color.black, width=4, label="机械能",graph = gd1)

    t = 0
    dt = 0.0004
    time.sleep(2)
    while True:
        rate(3000)
        if ball.pos.y <= ball.radius:
            F = k * mag(ball.pos-vec(ball.pos.x,0,ball.pos.z)) * norm(ball.pos-vec(ball.pos.x,0,ball.pos.z))
            ball.a = gvec + F / ball.m

        else:
            F = vec(0,0,0)
            ball.a = gvec + F / ball.m
            Ep1 = 0
        ball.v += ball.a * dt
        ball.pos += ball.v * dt
        t += dt

        Ek = 1/2 * ball.m * mag2(ball.v)
        Ep2 = ball.m * g * mag(ball.pos-vec(ball.pos.x,0,ball.pos.z))

        curve_Ek.plot(pos = (t,Ek))
        curve_Ep1.plot(pos = (t,Ep1))
        curve_Ep2.plot(pos = (t,Ep2))
        curve_E.plot(pos = (t,Ek + Ep1 + Ep2))

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    ziyouluoti()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
