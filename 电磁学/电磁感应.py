# -*- coding: utf-8 -*- 
# @Time : 2024/1/24 8:12 
# @Author : 吴嘉军 
# @File : 电磁感应.py
#import time

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def dianciganying(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    scene = canvas(title="电磁感应", center=vec(0, 0, 0), autoscale=False, height=800, width=800,
                   align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 35

    cj = Template()
    cj.get_rectangular_coordinate_system()
    # cj.get_point_origin()
    gd = cj.get_graph()
    gd.title = "电动势随时间变化图像"
    gd1 = cj.get_graph()
    gd1.title = "切割磁感线速度随时间变化图像"
    gd2 = cj.get_graph()
    gd2.title = "安培力随时间变化图像"


    #定义常量
    length = 40
    width = 40
    h = 12
    B = 1
    L = 12
    v = vec(10,0,0)
    m = 1
    R = 6
    force_B = vec(0,0,0)


    N_box = box(pos=vec(0, h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.red, opacity=0.5)  # N板
    S_box = box(pos=vec(0, -h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.blue, opacity=0.5)  # S板
    h = vec(N_box.pos - S_box.pos)
    comp = compound([
        N_box, S_box,
    ])
    if B < 0:
        comp.rotate(pi, axis=vec(0, 0, 1))

    if B <0:
        for m in range(int(N_box.width // 4 + 1)):
            for n in range(int(N_box.length // 4 + 1)):
                e_l = MagneticLine().__int__(length=abs((N_box.pos.y - S_box.pos.y)))
                e_l.pos = vec(4 * n + (-N_box.length / 2), -(mag(h) / 2) * 0.8, 4 * m + (-N_box.width / 2))
                # e_l.rotate(pi)
                e_l.opacity = 0.5
                e_l.size = 0.8 * e_l.size
        N_label = label(pos=S_box.pos, text="N极")
        N_label.yoffset = 8
        S_lable = label(pos=N_box.pos, text="S极")
        S_lable.yoffset = -8
    else:
        for m in range(int(N_box.width // 4 + 1)):
            for n in range(int(N_box.length // 4 + 1)):
                e_l = MagneticLine().__int__(length=abs((N_box.pos.y - S_box.pos.y)))
                e_l.pos = vec(4 * n + (-N_box.length / 2), (mag(h) / 2) * 0.8, 4 * m + (-N_box.width / 2))
                e_l.rotate(pi,axis=vec(0,0,1))
                e_l.opacity = 0.5
                e_l.size = 0.8 * e_l.size
        N_label = label(pos=N_box.pos, text="N极")
        N_label.yoffset = 8
        S_lable = label(pos=S_box.pos, text="S极")
        S_lable.yoffset = -8

    B = (S_box.pos - N_box.pos).norm() * B
    # 隐藏两块磁板
    comp.visible = False

    # 电路
    elcir = ElectricCircuit()
    wire1 = elcir.add_wire(pos=vec(0, 0, L / 2), axis=vec(0, 0, -(L)))
    wire2 = elcir.add_wire(pos=vec(30, 0, L / 2), axis=vec(-60, 0, 0))
    wire3 = elcir.add_wire(pos=vec(30, 0, -L / 2), axis=vec(-60, 0, 0))
    wire4 = elcir.add_wire(pos=vec(-30,0,-L/2) ,axis=vec(0, 0, (L)))
    wire_L = wire1.axis

    arrE = arrow(pos=wire1.pos + vec(0, 0, -(L)/2) + vec(-0, 1.5, 0), axis=wire1.axis*0.5, color=color.black, shaftwidth = 0.1)
    arrv = arrow(pos=wire1.pos + vec(0, 0, -(L)/2), axis=v, color=color.yellow, shaftwidth = 0.1)
    arrF = arrow(pos=wire1.pos + vec(0, 0, -(L)/2)+ vec(-0, -1.5, 0), color=color.red, shaftwidth = 0.1)

    #动生电动势
    def motional_E(B = vec(1,0,0),L=vec(0,0,1),v=vec(0,0,0)):
        motional_E = cross(v,B) * mag(L)
        return motional_E
    #安培力
    def force_B(I = 0, L = vec(0,0,1), B = vec(1,0,0)):
        f_B = I * cross(L, B)
        return f_B


    curve_m_E =gcurve(
        graph = gd,label = "动生电动势",width = 4,color = color.black
    )
    curve_v = gcurve(
        graph = gd1,label = "切割磁感线速度",width = 4,color = color.yellow
    )
    curve_F = gcurve(
        graph = gd2,label = "安培力",width = 4,color = color.red
    )
    time.sleep(2)
    t = 0
    dt = 0.0001
    wire1.v = v
    while True:
        t += dt
        rate(2000)
        m_E = motional_E(B=B, L=wire_L, v=wire1.v)
        wire1.pos += wire1.v * dt
        arrE.pos = wire1.pos + vec(0, 0, -(L)/2) + vec(-0, 1.5, 0)
        arrE.axis = m_E * 0.1
        arrv.pos = wire1.pos + vec(0, 0, -(L)/2)
        arrv.axis = wire1.v
        curve_m_E.plot(t,mag(m_E))
        curve_v.plot(t,mag(wire1.v))

        if wire1.v.x>0:
            I = mag(m_E / R)
        else:
            I = -mag(m_E / R)
        # print(I)
        f_B = force_B(I=I,L=wire_L,B=B)
        arrF.pos = wire1.pos + vec(0, 0, -(L) / 2) + vec(-0, -1.5, 0)
        arrF.axis = f_B
        curve_F.plot(t, mag(f_B))
        # f_B = vec(0,0,0)        #合力为0
        wire1.a = f_B / m
        wire1.v += wire1.a * dt
        wire1.pos += wire1.v * dt












# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    dianciganying('电磁感应')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
