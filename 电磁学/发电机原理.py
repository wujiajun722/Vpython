# -*- coding: utf-8 -*- 
# @Time : 2024/1/28 8:43 
# @Author : 吴嘉军 
# @File : 发电机原理.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
from 模板 import *

def fadianjiyuanli(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    bj = Template()
    sence = bj.get_scene()
    sence.title = "发电机原理"
    sence.width = 1000
    sence.height = 1000
    sence.range = 21
    sence.center = vec(0, -1.5, 0)
    # bj.get_point_origin()
    bj.get_msg_origin()
    dg = bj.get_graph()
    dg.title = "电流随时间变化图像"

    # 定义参数
    h = 25
    length = 40
    width = 40
    B = 1
    L = 10
    R = 6
    w0 = vec(0,0,0.5)


    N_box = box(pos=vec(0, h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.red, opacity=0.5)  # N板
    S_box = box(pos=vec(0, -h / 2, 0), size=vec(length / 2, 0.1, width / 2), color=color.blue, opacity=0.5)  # S板
    h = vec(N_box.pos - S_box.pos)
    comp = compound([
        N_box, S_box,
    ])
    if B < 0:
        comp.rotate(pi, axis=vec(0, 0, 1))

    if B < 0:
        for m in range(int(N_box.width // 10 + 1)):
            for n in range(int(N_box.length // 10 + 1)):
                e_l = MagneticLine().__int__(length=abs((N_box.pos.y - S_box.pos.y)))
                e_l.pos = vec(10 * n + (-N_box.length / 2), -(mag(h) / 2) * 0.8, 10 * m + (-N_box.width / 2))
                # e_l.rotate(pi)
                e_l.opacity = 0.5
                e_l.size = 0.8 * e_l.size
        N_label = label(pos=S_box.pos, text="N极")
        N_label.yoffset = 8
        S_lable = label(pos=N_box.pos, text="S极")
        S_lable.yoffset = -8
    else:
        for m in range(int(N_box.width // 10 + 1)):
            for n in range(int(N_box.length // 10 + 1)):
                e_l = MagneticLine().__int__(length=abs((N_box.pos.y - S_box.pos.y)))
                e_l.pos = vec(10 * n + (-N_box.length / 2), (mag(h) / 2) * 0.8, 10 * m + (-N_box.width / 2))
                e_l.rotate(pi, axis=vec(0, 0, 1))
                e_l.opacity = 0.5
                e_l.size = 0.8 * e_l.size
        N_label = label(pos=N_box.pos, text="N极")
        N_label.yoffset = 8
        S_lable = label(pos=S_box.pos, text="S极")
        S_lable.yoffset = -8

    #只有四根磁场线
    # for n in range(2):
    #     for m in range(2):
    #         e_l = MagneticLine().__int__(length=abs((N_box.pos.y - S_box.pos.y)))
    #         e_l.pos = vec(N_box.length * n + (-N_box.length / 2), (mag(h) / 2) * 0.8, N_box.width* m + (-N_box.width / 2))
    #         e_l.rotate(pi, axis=vec(0, 0, 1))
    #         e_l.size = 0.8 * e_l.size
    B = (S_box.pos - N_box.pos).norm() * B

    elcir = ElectricCircuit()
    # el_cir = elcir.add_part_wire(vec(0, 0, 20), L, 6)

    wire1 = elcir.add_wire(pos=vec(-L / 2, 0, 14), axis=vec(3, 0, 0))
    wire2 = elcir.add_wire(pos=vec(L / 2, 0, 14), axis=vec(-3, 0, 0))
    extrusion(path=[
        wire1.pos,
        #最外面的导线
        wire1.pos + vec(0,0,6),
        wire1.pos + vec(L,0,6),

        wire1.pos + vec(L,0,0),
    ], shape=shapes.circle(radius=.1))
    # 电刷
    push1 = box(pos=wire1.pos + wire1.axis, size=vec(1.2, 0.5, 1))
    push2 = box(pos=wire2.pos + wire2.axis, size=vec(1.2, 0.5, 1))
    # 换向器
    commutator1 = Commutator().__int__(width=1.2, radius=(push2.pos.x - push1.pos.x - 1.4) / 2, thickness=0.1, h=0.5)
    commutator1.pos = push1.pos
    commutator1.pos.x = 0
    # commutator1.rotate(pi/2,axis=vec(0,0,1))

    # 导线
    cyl1 = cylinder(pos=commutator1.pos - vec(0, 0.3, 0), axis=vec(0, 0, -8), radius=0.1)
    cyl2 = cylinder(pos=commutator1.pos + vec(0, 0.3, 0), axis=vec(0, 0, -8), radius=0.1)
    cyl3 = extrusion(path=[
        cyl1.pos + cyl1.axis,
        cyl1.pos + cyl1.axis + vec(8, 0, 0),
        cyl1.pos + cyl1.axis + vec(8, 0, -15),
        cyl1.pos + cyl1.axis + vec(-8, 0, -15),
        cyl1.pos + cyl1.axis + vec(-8, 0, 0),
        cyl2.pos + cyl2.axis
    ], shape=shapes.circle(radius=.1))
    labela = text(text="A", pos=cyl1.pos + cyl1.axis + vec(8, 0, 0), )
    labelb = text(text="B", pos=cyl1.pos + cyl1.axis + vec(8, 0, -15), )
    labelc = text(text="C", pos=cyl1.pos + cyl1.axis + vec(-8, 0, -15), )
    labeld = text(text="D", pos=cyl1.pos + cyl1.axis + vec(-8, 0, 0), )

    cyl4 = compound([cyl1, cyl2, cyl3, commutator1, labela, labelb, labelc, labeld])
    cyl4.rotate(pi / 2, axis=vec(0, 0, 1))

    dt = .00001
    t = 0
    arr_I1 = arrow(pos=labela.pos + vec(0.5, 0, -7.5), axis=(labelb.pos - labela.pos) * .5,
                   shaftwidth=0.15, color=color.red)
    arr_I2 = arrow(pos=labeld.pos + vec(0.5, 0, -7.5), axis=(labelb.pos - labela.pos) * .5,
                   shaftwidth=0.15, color=color.red)
    arr_I = arrow(pos=wire1.pos + vec(L/2,0.3,6.3),
                   shaftwidth=0.15, color=color.red)

    arr_v1 = arrow(pos=labela.pos + vec(0.5, 0, -7.5),
                  shaftwidth=0.15, color=color.yellow)

    arr_v2 = arrow(pos=labeld.pos + vec(0.5, 0, -7.5),
                  shaftwidth=0.15, color=color.yellow)

    label_I1 = label(pos=arr_I1.pos + arr_I1.axis, text="电流I")
    label_I2 = label(pos=arr_I1.pos + arr_I1.axis, text="电流I")
    labela_v = label(
        pos = arr_v1.pos + arr_v1.axis,text = "切割磁感线速度"
    )

    curve_I = gcurve(
        graph = dg,width = 4,color = color.red,label = "电流"
    )


    def motional_E(B = vec(1,0,0),L=vec(0,0,1),v=vec(0,0,0)):
        motional_E = cross(v,B) * mag(L)
        return motional_E
    #求速度
    def v(w0 = vec(0,0,1),ro = vec(1,0,0)):
        v = cross(w0,ro)
        return v

    while True:
        rate(20)
        cyl4.rotate(2*pi*t,axis=vec(0,0,1))
        labela_newpos1 = cyl4.compound_to_world(labela.pos)
        t += dt

        #求出ab导线中点的坐标，bc导线中点的坐标
        newpos1 = cyl4.compound_to_world(labela.pos) + vec(0.5, 0, -7.5)  # compound_to_world()是组合物的一个方法，可以求组合物中某一个物体的位置
        newpos2 = cyl4.compound_to_world(labeld.pos) + vec(0.5, 0, -7.5)  # compound_to_world()是组合物的一个方法，可以求组合物中某一个物体的位置
        #求出abcd四个点的坐标
        labela_newpos = cyl4.compound_to_world(labela.pos)
        labelb_newpos = cyl4.compound_to_world(labelb.pos)
        labelc_newpos = cyl4.compound_to_world(labelc.pos)
        labeld_newpos = cyl4.compound_to_world(labeld.pos)
        #导线ab的长度矢量，cd的长度矢量
        l_ab = labelb_newpos - labela_newpos
        l_cd = labeld_newpos - labelc_newpos
        l_ad = labeld_newpos - labela_newpos
        l_bc = labelc_newpos - labelb_newpos

        m_E1 = motional_E(B=B,L=l_ab,v=-v(w0,l_ad))
        m_E2 = motional_E(B=B,L=l_cd,v=v(w0,l_bc))
        I = mag(m_E1 / R)
            # I = mag(m_E1 / R)

        arr_I1.pos = newpos1
        arr_I1.axis = m_E1 * .1
        arr_I2.pos = newpos2
        arr_I2.axis = m_E2 * .1
        label_I1.pos = arr_I1.pos + arr_I1.axis
        label_I2.pos = arr_I2.pos + arr_I2.axis

        arr_v1.axis = -v(w0,l_ad)
        arr_v1.pos = newpos1
        arr_v2.axis = v(w0,l_bc)
        arr_v2.pos = newpos2
        labela_v.pos = arr_v1.pos + arr_v1.axis


        arr_I.axis = vec(-0.5,0,0) * I
        curve_I.plot(t,I)





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    fadianjiyuanli('发电机原理')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
