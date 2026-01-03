# -*- coding: utf-8 -*- 
# @Time : 2024/1/4 20:08 
# @Author : 吴嘉军 
# @File : 弹簧简谐运动.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
from vpython import *
import time

def jianxieyundong():
    print("弹簧简谐运动")
    t = 0
    dt = 0.0002
    m = 1
    v0 = vec(-30,0,0)
    k = 16.0
    size = 2
    F = vec(0,0,0)
    time.sleep(2)

    scene = canvas(
        width = 1000,height = 800,background = vec(0.6,0.6,0),align = "left",center = vec(0,10,0),range = 18
    )

    floor = box(
        length = 30,height = 0.1,width = 10,color = vec(0,0.8,0.3),pos = vec(0,0,0)
    )

    wall = box(
        length = 3,height = 10,width = 10,color = vec(0,0.8,0.3),pos = vec(-15,5,0)
    )

    point_origin = sphere(pos = vec(0,0,3),color = color.red,radius = 0.2,label = "原点")
    # line = cylinder(pos=origin.pos + vec(0,10,0),axis = vec(0,-20,0),radius = 0.1)
    point_min = sphere(pos = vec(-7.5,0,3),color = color.red,radius = 0.2,label = "最近点")
    point_max = sphere(pos = vec(7.5,0,3),color = color.red,radius = 0.2,label = "最远点")
    square = box(
        length = size,height = size,width = size,pos = vec(0,floor.height + 0.5*size,0)
    )
    square.m = m
    square.v = v0
    spring = helix(
        pos = vec(-15,floor.height + 0.5*size,0),radius = 0.8,axis = square.pos-vec(-15,floor.height + 0.5*size,0)
    )

    cylinder_Ek = cylinder(
        pos = vec(-12,20,0),axis = vec(10,0,0),color = color.white,radius = 0.5
    )

    cylinder_Ep = cylinder(
        pos=vec(-12, 18, 0), axis=vec(10, 0, 0), color=color.white, radius=0.5
    )

    cylinder_E = cylinder(
        pos=vec(-12, 16, 0), axis=vec(10, 0, 0), color=color.white, radius=0.5
    )

    msg1 = label(pos=vec(-15, 20, 0), box=False, height=18, align="left")
    msg2 = label(pos=vec(-16, 18, 0), box=False, height=18, align="left")
    msg3 = label(pos=vec(-15, 16, 0), box=False, height=18, align="left")
    msg4 = label(pos=vec(0,-3,3), box=False, height=18, align="left")
    msg5 = label(pos=vec(-7.5,-3,3), box=False, height=18, align="left")
    msg6 = label(pos=vec(7.5,-3,3), box=False, height=18, align="left")
    msg1.text = "动能"
    msg2.text = "弹性势能"
    msg3.text = "机械能"
    msg4.text = "原点O"
    msg5.text = "A"
    msg6.text = "B"



    #建立一个坐标系
    gd1 = graph(
        title="速度、位移关于时间的变化图像", height=500, width=600, xtitle="t(s)", ytitle="v(m/s)", align="left"
    )
    gd2 = graph(
        title="能量关于时间的变化图像", height=500, width=600, xtitle="t(s)", ytitle="E(J)", align="left"
    )


    curve_v = gcurve(graph = gd1,color = color.red,width = 4,label = "速度")
    curve_x = gcurve(graph = gd1,color = color.blue,width = 4,label = "位移")

    curve_Ek = gcurve(graph=gd2, color=color.red, width=4, label="动能")
    curve_Ep = gcurve(graph=gd2, color=color.blue, width=4, label="重力势能")
    curve_E = gcurve(graph=gd2, color=color.black, width=4, label="机械能")
    while True:
        rate(500)
        spring.axis = square.pos-spring.pos
        l = mag(spring.axis)
        F = -k * (square.pos - vec(0,floor.height + 0.5*size,0))
        # print(f"{l} + {F}")
        square.a = F/square.m
        square.v += square.a * dt
        square.pos += square.v * dt



        t += dt
        cylinder_Ek.axis.x = 1/2 * square.m * mag2(square.v) * 0.05
        cylinder_Ep.axis.x = 1/2 * k * mag2(square.pos - vec(0,floor.height + 0.5*size,0))*0.05
        cylinder_E.axis.x = (cylinder_Ek.axis.x + cylinder_Ep.axis.x)
        curve_x.plot(pos = (t,(square.pos - vec(0,floor.height + 0.5*size,0)).x*2))
        curve_v.plot(pos = (t,(square.v).x))

        curve_Ek.plot(pos = (t,cylinder_Ek.axis.x))
        curve_Ep.plot(pos = (t,cylinder_Ep.axis.x))
        curve_E.plot(pos = (t,cylinder_E.axis.x))






# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    jianxieyundong()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
