# -*- coding: utf-8 -*- 
# @Time : 2024/1/4 14:16 
# @Author : 吴嘉军 
# @File : 单摆.py
import time
from vpython import *

def danbai():
    k = 150000
    g = 9.8
    gvec = vec(0, -g, 0)
    m = 1
    size = 0.5
    L = 10
    theta = pi/4
    lift_ed = vec(-sin(theta), -cos(theta), 0)
    not_lift_ed = vec(0, -1, 0)

    sence = canvas(
        width=800, height=600, range=10, center=vec(0, -(L / 2), 0), background=vec(0.6, 0.6, 0)

    )

    ceiling = box(
        length=30, height=0.05, width=10, opacity=0.5, pos=vec(0, 0, 0), color=vec(0, 0.8, 0.5)
    )
    initial_pos = vec(0, 0, 0) + (L) * lift_ed
    ball = sphere(
        pos=initial_pos, radius=size, color=color.red, make_trail=True, trail_radius=0.05
    )
    # 任意角度圆锥摆，这里是单摆最一般的情形，z轴方向有一个任意速度
    # ball.v = vec(1, 1, 5)


    #单摆运动里，有一种特殊情况，圆锥摆
    ball.v = vec(0,0,sqrt(g*tan(theta)*L*sin(theta)))

    # 单摆,z轴的方向上，速度为0
    # ball.v = vec(0,0,0)

    spring = cylinder(
        pos=vec(0, 0, 0), radius=0.03, color=color.black, axis=ball.pos - vec(0, 0, 0)
    )

    fs_arrow = arrow(
        color=color.blue, shaftwidth=0.05,pos = ball.pos,label = "绳子弹力"
    )
    v_arrow = arrow(
        color=color.blue, shaftwidth=0.05,pos = ball.pos,label = "速度"
    )
    g_arrow = arrow(
        color=color.blue, shaftwidth=0.05,pos = ball.pos,label = "重力加速度"
    )
    t = 0
    dt = 0.0002

    time.sleep(2)
    while True:
        rate(2000)
        spring.axis = ball.pos - spring.pos
        fs = -k * (mag(spring.axis) - L) * norm(spring.axis)
        fs_arrow.axis = fs * 0.1
        # print(mag(fs_arrow.axis))
        fs_arrow.pos = ball.pos

        g_arrow.axis = gvec*0.5
        g_arrow.pos = ball.pos



        ball.a = gvec + fs / m
        ball.v += ball.a * dt
        v_arrow.axis = ball.v * 0.5
        v_arrow.pos = ball.pos

        ball.pos += ball.v * dt
        t += dt
if __name__ =='__main__':
    danbai()