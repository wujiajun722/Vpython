# -*- coding: utf-8 -*- 
# @Time : 2024/1/21 16:21 
# @Author : 吴嘉军 
# @File : 洛伦兹力.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def luokunzili(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。
    scene = canvas(title="洛伦兹力", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000,
                   align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 20
    d = 8
    cj = Template()
    cj.get_rectangular_coordinate_system()
    # cj.get_point_origin()
    N_box = box(pos=vec(0, d / 2, 0), size=vec(20, 0.1, 16), color=color.red)  # 正电荷电板
    zheng_label = label(pos=N_box.pos, text="N极")
    zheng_label.yoffset = 8
    S_box = box(pos=vec(0, -d / 2, 0), size=vec(20, 0.1, 16), color=color.blue)  # 负电荷电板
    fu_lable = label(pos=S_box.pos, text="S极")
    fu_lable.yoffset = -8

    #定义初始量
    e0_m = 9*10**(-31)
    e0_charge = 1.6*10 ** (-19)
    d = vec(N_box.pos - S_box.pos)

    #电子的速度
    v0 = vec(0.8*10**8,0,0)       #速度沿着x轴方向
    # v0 = vec(0,8*10**8,0)         #速度沿着y轴方向
    # v0 = vec(0,0,0.8*10**8)       #速度沿着z轴方向



    B = vec(0,-0.00015,0)
    # 定义磁场线
    # e_l = ElectricLine()
    # e_l.__int__()
    e_ls = []
    for m in range(int(N_box.width // 3 + 1)):
        for n in range(int(N_box.length // 3 + 1)):
            e_l = MagneticLine().__int__(length=N_box.pos.y - S_box.pos.y)
            e_l.pos = vec(3 * n + (-N_box.length / 2), (mag(d) / 2) * 0.7, 3 * m + (-N_box.width / 2))
            e_l.rotate(pi)
            e_l.opacity = 0.7
            e_l.size = 0.7 * e_l.size

    N_box.visible = False
    S_box.visible = False
    #洛伦兹力
    def force_B(q,v,B):
        force_B = q * cross(v, B)
        return force_B

    ball = sphere(pos=vec(0, 0, 0), radius=0.2, color=color.red,make_trail = True)
    ball.trail_radius = 0.01
    ball_lab = label(pos=ball.pos, text=f"电子 ")
    ball.v = v0
    arrow_v = attach_arrow(ball, "v", scale=4 * 10 ** (-8), shaftwidth=0.05, color=color.yellow)
    v_lab = label(pos=arrow_v.pos + arrow_v.axis, text=f"速度 ")
    ball.f = force_B(e0_charge, ball.v, B)
    ball.a = ball.f / e0_m
    arrow_a = attach_arrow(ball, "a", scale=3 * 10 ** (-15), shaftwidth=0.05, color=color.yellow)
    a_lab = label(pos=arrow_a.pos + arrow_a.axis, text=f"洛伦兹力")

    dt = 0.0000000001
    # time.sleep(3)
    # while (ball.pos.y) >= fu_box.pos.y and abs(ball.pos.x) <= zheng_box.length / 2 + 1:
    while True:
        rate(80)
        ball.f = force_B(e0_charge, ball.v, B)
        ball.a = ball.f / e0_m
        ball.v += ball.a * dt
        ball.pos += ball.v * dt
        v_lab.pos = arrow_v.pos + arrow_v.axis
        a_lab.pos = arrow_a.pos + arrow_a.axis
        ball_lab.pos = ball.pos


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    luokunzili('洛伦兹力')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
