# -*- coding: utf-8 -*- 
# @Time : 2024/1/25 14:04 
# @Author : 吴嘉军 
# @File : 电荷在复合场中的运动.py
import time

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def fuhechangzhongyundong(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    bj = Template()
    sence = bj.get_scene()
    sence.width = 1000
    sence.height = 1000
    sence.range = 20
    sence.center = vec(0,-1.5,0)
    # bj.get_point_origin()
    bj.get_msg_origin()
    x_shaft = arrow(pos=vec(-15, 0, 0), axis=vec(30, 0, 0), shaftwidth=0.1)
    y_shaft = arrow(pos=vec(0, -15, 0), axis=vec(0, 30, 0), shaftwidth=0.1)
    # z_shaft = arrow(pos=vec(0, 0, -5), axis=vec(0, 0, 10), shaftwidth=0.1)
    msg_x = label(color=color.red, pos=x_shaft.pos + x_shaft.axis, height=20, box=False)
    msg_y = label(color=color.red, pos=y_shaft.pos + y_shaft.axis, height=20, box=False)
    # msg_z = label(color=color.red, pos=z_shaft.pos + z_shaft.axis, height=20, box=False)
    msg_x.text = "x轴"
    msg_y.text = "y轴"
    # msg_z.text = "z轴"


    # 写入磁场
    m_ls = []
    for m in range(9):
        for n in range(6):
            m_l = MagneticLine().__int__()
            m_l.pos = vec((3.75 * m) - 15,3.5*n,0)
            m_l.rotate(pi/2,axis=vec(-1,0,0),origin=m_l.pos)
            m_l.opacity = 0.5

            m_ls.append(m_l)

    # 写入电场
    e_ls = []
    for l in range(10):
        e_l = ElectricLine().__int__(20)
        e_l.pos = vec(3*l - 15,-20,0)
        e_l.opacity = 0.5

        e_ls.append(e_l)

    #定义常量
    # v0 = vec(0,4,0)
    B = vec(0,0,-1)
    q_charter = 1
    h = 4
    m = 0.5
    v0 = vec(0,2*q_charter*mag(B)*h/m,0)
    U = 2*sqrt(3) * mag2(v0) * m/ (8*h*q_charter*(2+sqrt(3)))

    ball = sphere(pos = vec(0,h,0),radius = 0.25,make_trail = 0.1,trail_radius = 0.05,color = color.red)
    ball.trail_color = color.red
    ball.a = vec(0,0,0)
    ball.v = v0
    # 洛伦兹力
    def force_B(q, v, B):
        force_B = q * cross(v, B)
        return force_B
    #电场力

    def force_E(q,U,d):
        force_E = q * U/mag(d) * norm(d)       #d是矢量，指的是正极板到负极板之间的距离，d的方向与电场线的方向一致
        return force_E
    arr = attach_arrow(ball,"v",scale=0.2,shaftwidth=0.1,color=color.yellow)
    # arr.axis = ball.v
    label_v = label(pos = arr.pos + arr.axis,text = "速度")
    label_ball = label(pos = ball.pos,text = "正电荷")

    dt = 0.0001
    time.sleep(1)
    while True:
        rate(5000)
        if ball.pos.y >= 0:
            b_f = force_B(q_charter,ball.v,B)
        else:
            b_f = force_E(q_charter,U,d=vec(0,1,0))
        ball.a = b_f / m
        ball.v += ball.a * dt
        ball.pos += ball.v * dt
        label_v.pos = arr.pos + arr.axis
        label_ball.pos = ball.pos
        if abs(ball.pos.x) < 0.15 and ball.pos.y > 0 and ball.v.y<0:
            break



# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    fuhechangzhongyundong('电荷在复合场中的运动')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
