# -*- coding: utf-8 -*- 
# @Time : 2024/1/23 9:04 
# @Author : 吴嘉军 
# @File : 安培力.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *

def anpeili(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    scene = canvas(title="安培力", center=vec(0, 0, 0), autoscale=False, height=800, width=800,
                   align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 35


    #定义
    I = -2
    length = 40
    width = 30
    L = 12
    B = -2
    h = 8
    wire_m = 1
    cj = Template()
    cj.get_rectangular_coordinate_system()
    dg1 = cj.get_graph()
    dg1.title = "速度随时间的变化图像"
    dg2 = cj.get_graph()
    dg2.title = "安培力随时间的变化图象"
    # cj.get_point_origin()
    N_box = box(pos=vec(0, h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.red, opacity = 0.5)  # N板
    S_box = box(pos=vec(0, -h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.blue, opacity = 0.5)  # S板
    comp = compound([
        N_box, S_box,
    ])
    if B<0:
        comp.rotate(pi,axis=vec(0,0,1))


    h = vec(N_box.pos - S_box.pos)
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
    #隐藏两块磁板
    comp.visible = False

    # 安培力
    def force_B(I, L, B):
        force_B = I * cross(L, B)
        return force_B

    #电路
    elcir = ElectricCircuit()
    el_cir = elcir.add_part_wire(vec(0,0,20),L,40)
    wire = elcir.add_wire(pos=vec(0, 0.2, L / 2), axis=vec(0, 0, -(L)))
    if I>0:
        arr1 = arrow(pos= wire.pos + vec(0.8, 0.5,0), axis=wire.axis, color=color.red ,shaftwidth = 0.2)
        el_cir.rotate(-pi/2,axis=vec(0,1,0),origin=vec(0,0,0))
    else:
        arr1 = arrow(pos=wire.pos + vec(0.8, 0.5, 0), axis=-wire.axis, color=color.red, shaftwidth=0.2)
        el_cir.rotate(-pi / 2, axis=vec(0, 1, 0), origin=vec(0, 0, 0))
        time.sleep(2)
        el_cir.rotate(pi,axis = vec(-1,0,0))
    wire_L = wire.axis
    wire_f = force_B(I, wire_L, B)
    wire.a = wire_f / wire_m
    arr_a = arrow(pos = wire.pos + wire.axis / 2,shaftwidth=0.05, color=color.yellow,axis = wire.a)
    wire.v = vec(0,0,0)
    curve_v = gcurve(
        graph = dg1,width = 4,color = color.red,label = "导线的速度"
    )
    curve_F = gcurve(
        graph = dg2,width = 4,color = color.yellow,label = "安培力"
    )

    anpeili_label = label(
        pos = arr_a.pos + arr_a.axis,text = "安培力"
    )
    t = 0
    dt = 0.0001
    while abs(wire.pos.x) <= length/2 and abs(wire.pos.y) <=width/2:
        t+=dt
        rate(2000)
        if abs(wire.pos.x) <= length/4 and abs(wire.pos.y) <=width/4:
            wire_f = force_B(I,wire_L,B)
        else:
            wire_f = vec(0,0,0)
        wire.a = wire_f / wire_m
        wire.v += wire.a * dt
        wire.pos += wire.v * dt
        if I > 0:
            arr1.pos = wire.pos + vec(0.8, 0.5, 0)
        else:
            arr1.pos = wire.pos + vec(0.8, 0.5, -L)
        arr_a.pos = wire.pos + wire.axis / 2
        arr_a.axis = wire.a
        curve_v.plot(t,mag(wire.v))
        curve_F.plot(t,mag(wire_f))
        anpeili_label.pos = arr_a.pos + arr_a.axis
    print("离开了磁场")




# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    anpeili('安培力')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
