# -*- coding: utf-8 -*- 
# @Time : 2024/1/15 19:03 
# @Author : 吴嘉军 
# @File : 斜坡.py
import time

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
from 模板 import *

def xiepo():
    # 在下面的代码行中使用断点来调试脚本。
    print(f'斜坡')  # 按 Ctrl+F8 切换断点。
    cj = Template()
    cj.get_scene()
    floor = cj.get_floor()
    gd = cj.get_graph()
    gd1 = cj.get_graph()
    cj.get_rectangular_coordinate_system()
    # cj.get_point_origin()


    sheta = pi/14
    in_p = InclinedPlane().__int__(sheta, 25)
    in_p.color = floor.color
    size = 0.8
    m = 1
    x = -10
    g = vec(0,-9.8,0)
    h = 0
    a_N = vec(0, 0, 0)
    #因为斜坡有厚度，厚度为0.1，所以拿球的半径，加上0.05除以cos，再加上x的tan，再加上地板的厚度的一半
    # sphere1 = sphere(pos = vec(x,(size + 0.05)/cos(sheta) + x * tan(sheta) + floor.height/2,0),radius = size)
    sphere1 = sphere(pos = vec(x,size + floor.height/2,0),radius = size)
    curve_v = gcurve(
        graph = gd,width = 4,label = "速度"
    )
    curve_Ek = gcurve(
        graph = gd1,width = 2,label = "动能",color = color.red
    )
    curve_Ep = gcurve(
        graph = gd1,width = 2,label = "重力势能",color = color.blue
    )
    curve_E = gcurve(
        graph = gd1,width = 4,label = "机械能",color = color.yellow
    )
    sphere1.v = vec(5,0,0)
    dt = 0.0001
    t = 0
    time.sleep(2)
    sphere1.a = vec(0,0,0)
    sphere1.an = vec(0,0,0)
    sphere1.ag = vec(0,0,0)
    arrow_a = attach_arrow(sphere1, "a", scale=1, shaftwidth=0.3 * size,color=color.yellow)
    arrow_ag = attach_arrow(sphere1, "ag", scale=1, shaftwidth=0.3 * size,color=color.yellow)
    arrow_an = attach_arrow(sphere1, "an", scale=1, shaftwidth=0.3 * size,color=color.yellow)

    arrow_v = attach_arrow(sphere1, "v", scale=2.0, shaftwidth=0.1 * size)
    a_lab = label(pos = arrow_a.pos,text = f"合力 = {round(mag(sphere1.a),3)}")
    ag_lab = label(pos = arrow_ag.pos,text = f"重力 = {round(mag(sphere1.a),3)}")
    an_lab = label(pos = arrow_an.pos,text = f"支撑力 = {round(mag(sphere1.a),3)}")
    v_lab = label(pos = arrow_v.pos,text = "速度")
    while True:
        rate(3000)
        arrow_a.stop()       #如果只画合力
        arrow_v.start()

        arrow_an.start()        #如果要画分力用下面
        arrow_ag.start()
        a_lab.pos = arrow_a.pos + arrow_a.axis
        ag_lab.pos = arrow_ag.pos + arrow_ag.axis
        an_lab.pos = arrow_an.pos + arrow_an.axis
        a_lab.xoffset = -5
        a_lab.yoffset = -5
        a_lab.text = f"合力 = {round(mag(sphere1.a),3) * m}"
        ag_lab.text = f"重力 = {round(mag(sphere1.ag),3) * m}"
        an_lab.text = f"支撑力 = {round(mag(sphere1.an),3) * m}"
        v_lab.pos = arrow_v.pos + arrow_v.axis
        v_lab.xoffset = 5
        v_lab.yoffset = 5
        v_lab.text = f"速度 = {round(mag(sphere1.v),3)}"

        t += dt
        if sphere1.pos.x >= -size * tan(sheta/2) and sphere1.v.x >= 0:
            sphere1.v.x = mag(sphere1.v) * cos(sheta)
            sphere1.v.y = mag(sphere1.v) * sin(sheta)
            a_N.x = -mag(g) * cos(sheta) * sin(sheta)
            a_N.y = mag(g) * cos(sheta) * cos(sheta)
            a_N.z = 0
            h = sphere1.pos.x * tan(sheta)
        else:
            a_N = vec(0,9.8,0)
            if sphere1.v.x < 0 and sphere1.pos.x<=-size * tan(sheta/2):
                sphere1.v.x = -mag(sphere1.v)
                sphere1.v.y = 0
        if sphere1.v.x < 0 and sphere1.pos.x>=-size * tan(sheta/2):
            # print(f"速度为{sphere1.v}")
            h = (sphere1.pos.x + size * tan(sheta/2)) * tan(sheta)
            sphere1.v.x = -mag(sphere1.v) * cos(sheta)
            sphere1.v.y = -mag(sphere1.v) * sin(sheta)
            a_N.x = -mag(g) * cos(sheta) * sin(sheta)
            a_N.y = mag(g) * cos(sheta) * cos(sheta)
            a_N.z = 0
        sphere1.an = a_N
        sphere1.ag = g
        sphere1.a = sphere1.an + sphere1.ag
        sphere1.v += sphere1.a * dt
        sphere1.pos += sphere1.v * dt


        #画图像
        # curve_v.plot(pos=(t, mag(sphere1.v)))
        # curve_Ek.plot(pos = (t,1/2 * m * mag2(sphere1.v)))
        # curve_Ep.plot(pos = (t, m * mag(g) * h))
        # curve_E.plot(pos = (t,1/2 * m * mag2(sphere1.v) + m * mag(g) * h))




# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    xiepo()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
