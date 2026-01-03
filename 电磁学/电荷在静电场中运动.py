# -*- coding: utf-8 -*- 
# @Time : 2024/1/21 14:14 
# @Author : 吴嘉军 
# @File : 电荷在静电场中运动.py
import time

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def dianhejingdianchangyundong(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    scene = canvas(title="电荷在静电场中运动", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000,
                   align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 20
    d = 20
    cj = Template()
    cj.get_rectangular_coordinate_system()
    # cj.get_point_origin()
    zheng_box = box(pos = vec(0,d/2,0),size=vec(20,0.1,8))    #正电荷电板
    zheng_label = label(pos = zheng_box.pos,text = "正电板")
    zheng_label.yoffset = 8
    fu_box = box(pos = vec(0,-d/2,0),size=vec(20,0.1,8))      #负电荷电板
    fu_lable = label(pos = fu_box.pos,text = "负电板")
    fu_lable.yoffset = -8

    e0_m = 9*10**(-31)
    e0_charge = 1.6*10 ** (-19)
    U0 = 200
    d = -vec(zheng_box.pos - fu_box.pos)
    v0 = vec(0.5*10**7,0,0)



    #定义电场线
    # e_l = ElectricLine()
    # e_l.__int__()
    e_ls = []
    for m in range(int(zheng_box.width//4 + 1)):
        for n in range(int(zheng_box.length//5 + 1)):
            e_l = ElectricLine().__int__(length=zheng_box.pos.y - fu_box.pos.y)
            e_l.pos = vec(5 * n + (-zheng_box.length/2),(mag(d) / 2) * 0.7,4 * m + (-zheng_box.width/2))
            e_l.rotate(pi)
            e_l.opacity = 0.4
            e_l.size = 0.7 * e_l.size

    def force_E(q,U,d):
        force_E = q * U/mag(d) * norm(d)       #d是矢量，指的是正极板到负极板之间的距离，d的方向与电场线的方向一致
        return force_E

    ball = sphere(pos = vec(-zheng_box.length/2,0,0),radius = 0.2,color = color.red)
    ball.v = v0
    arrow_v = attach_arrow(ball,"v",scale=4 * 10**(-7),shaftwidth=0.05,color=color.yellow)

    ball.f = force_E(e0_charge,U0,d)
    ball.a = ball.f / e0_m
    arrow_a = attach_arrow(ball, "a", scale=3 * 10 ** (-12), shaftwidth=0.05, color=color.yellow)
    v_lab = label(pos=arrow_v.pos + arrow_v.axis, text=f"速度 ")
    a_lab = label(pos=arrow_a.pos + arrow_a.axis, text=f"电场力")

    dt = 0.00000002
    # time.sleep(3)
    while (ball.pos.y) >= fu_box.pos.y and abs(ball.pos.x) <= zheng_box.length/2 + 1 and (ball.pos.y) <= zheng_box.pos.y:
        rate(50)
        ball.f = force_E(e0_charge,U0,d)
        ball.a = ball.f / e0_m
        ball.v += ball.a * dt
        ball.pos += ball.v * dt
        v_lab.pos = arrow_v.pos + arrow_v.axis
        a_lab.pos = arrow_a.pos + arrow_a.axis





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    dianhejingdianchangyundong('电荷在静电场中运动')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
