# -*- coding: utf-8 -*- 
# @Time : 2024/1/7 10:35 
# @Author : 吴嘉军 
# @File : 竖直圆周运动.py

from vpython import *
import time

from vpython import vector

from 模板 import Template


class 背景(Template):
    def __int__(self):
        super().__int__()


def shuzhiyuanzhouyundong():
    # 在下面的代码行中使用断点来调试脚本。
    print('竖直圆周运动')  # 按 Ctrl+F8 切换断点。
    cj = 背景()
    cj.get_scene().background = vec(0.6, 0.6, 0)
    cj.get_scene().center = vec(0, 0, 0)
    cj.get_floor().visible = False
    gd = cj.get_graph()
    point_origin = cj.get_point_origin()
    point_origin.visible = True
    cj.get_rectangular_coordinate_system()
    cj.get_msg_origin()
    curve_r = gcurve(
        graph=gd, width=1, color=color.black, label="小球纵坐标"
    )
    curve_v = gcurve(
        graph=gd, width=1, color=color.yellow, label="小球速度"
    )
    curve_a_n = gcurve(
        graph=gd, width=1, color=color.red, label="向心加速度"
    )
    curve_a_t = gcurve(
        graph = gd,width = 1,color = color.blue,label = "切向加速度"
    )
    # 参数
    L = 10
    gvec = vec(0, -9.8, 0)


    # 恰好能够经过最高点
    # v = vec(sqrt(5 * mag(gvec) * L), 0, 0)
    v = vec(20, 0, 0)
    dt = 0.0001
    t = 0

    # 初始化
    cyl = cylinder(
        pos=point_origin.pos, axis=vec(0, -L, 0), radius=0.05
    )
    ball = sphere(
        radius=0.5, color=color.red, pos=cyl.axis, make_trail=True
    )
    ball.v = v
    ball.a = vec(0, 0, 0)
    costheta = ball.pos.x / L
    sintheta = ball.pos.y / L
    a_n = -mag2(ball.v) / L * norm(ball.pos - point_origin.pos)
    a_n_arrow = arrow(
        pos = ball.pos,axis = a_n * 0.05,shaftwidth = 0.1,label = "向心加速度",color = color.red
    )
    a_t: vector = vec(0, 0, 0)
    a_t.x = mag(gvec) * sintheta * costheta
    a_t.y = -mag(gvec) * costheta * costheta
    a_t_arrow = arrow(
        pos=ball.pos, axis=a_t * 0.05, shaftwidth=0.1, label="切向加速度", color=color.blue
    )
    a_n_min = 100
    a_n1 = vec(0,0,0)
    y_max = -L
    msg = label(pos = vec(3,0,0),align = "left",height = 16)
    msg1 = label(pos = vec(3,-2,0),align = "left",height = 16)
    time.sleep(3)
    while mag(a_n) > mag(a_n1) and abs(mag(ball.pos) - L)<0.05 or ball.v.x>0:
        rate(5000)
        costheta = ball.pos.x / L
        sintheta = ball.pos.y / L
        a_n2 = -mag2(ball.v) / L * norm(ball.pos - point_origin.pos)
        a_t.x = mag(gvec) * sintheta * costheta
        a_t.y = -mag(gvec) * costheta * costheta
        a_n1 = -mag(gvec) * sintheta * norm(ball.pos - point_origin.pos)
        if sintheta>0 and mag(a_n1)>mag(a_n2):
            a_n = a_n1
        else:
            a_n = a_n2


        # 画图
        a_n_arrow.pos = ball.pos
        a_t_arrow.pos = ball.pos
        a_n_arrow.axis = a_n * 0.1
        a_t_arrow.axis = a_t * 0.5
        cyl.pos = point_origin.pos
        cyl.axis = ball.pos - point_origin.pos

        if a_n_min >=  mag(a_n):
            a_n_min = mag(a_n)


        if y_max <= ball.pos.y:
            y_max = ball.pos.y

        ball.a = a_n + a_t
        ball.v = ball.v + ball.a * dt
        ball.pos = ball.pos + ball.v * dt
        curve_r.plot(pos=(t, round(ball.pos.y, 2)))
        curve_a_n.plot(pos = (t,mag(a_n)))
        curve_a_t.plot(pos = (t,mag(a_t)))
        curve_v.plot(pos = (t,mag(ball.v)))
        msg.text = f"最小的向心加速度{round(a_n_min,3)}"
        msg1.text = f"最高点纵坐标{round(y_max,3)}"
        t += dt
    msg2 = label(pos = vec(3,5,0),align = "left",height = 22)
    if ball.v.x == 0:
        msg2.text = "小球速度为0"

    if mag(a_n) <= mag(a_n1):
        msg2.text = "小球的速度不够，v**2/L<gsinthate"

    if abs(mag(ball.pos) - L)>=0.05:
        msg2.text = "小球离开轨道"


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    shuzhiyuanzhouyundong()


    while True:
        t=0

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
