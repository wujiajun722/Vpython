# -*- coding: utf-8 -*- 
# @Time : 2024/1/14 10:59 
# @Author : 吴嘉军 
# @File : 两个点电荷的电场线.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from vpython import *
import time
def lianggejingdianhedianchangxian():
    # 在下面的代码行中使用断点来调试脚本。
    print(f'两个点电荷的电场线')  # 按 Ctrl+F8 切换断点。
    k = 9*10**9
    size = 0.1
    a_N = 8
    dt = 0.001
    Q1_charge = 10**(-5)
    Q2_charge = -10**(-5)
    m = 1


    #画图
    scene = canvas(title = "两个点电荷的电场线",center = vec(0,0,0),autoscale = False,height = 1000,width = 1000,background = vec(0,0.7,0.7))
    scene.range = 10
    Q1 = sphere(
        pos = vec(5,0,0),radius = size,color = color.blue
    )
    Q2 = sphere(
        pos=vec(-5, 0, 0), radius=size, color=color.blue
    )
    label_Q1 = label(
        pos = Q1.pos
    )
    label_Q1.xoffset = 3
    label_Q1.yoffset = 3
    label_Q1.text = f"{Q1_charge}"
    label_Q1.line = True

    label_Q2 = label(
        pos = Q2.pos
    )
    label_Q2.xoffset = 3
    label_Q2.yoffset = 3
    label_Q2.text = f"{Q2_charge}"
    label_Q2.line = True

    field_ball1 = []
    field_ball2 = []

    #平面图
    # for i in range(0, a_N, 1):
    #     s1 = sphere(
    #         pos=vec(size * cos(2 * pi * i / a_N), size * sin(2 * pi * i / a_N), 0) + Q1.pos,
    #         radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0))
    #     s1.opacity = 0.3
    #
    #     field_ball1.append(s1)
    # for i in range(0, a_N, 1):
    #      s2 = sphere(
    #         pos=vec(size * cos(2 * pi * i / a_N), size * sin(2 * pi * i / a_N), 0) + Q2.pos,
    #         radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0))
    #      s2.opacity = 0.3
    #      field_ball2.append(s2)


    #立体图
    for i1 in range(a_N):
        for i in range(0, a_N, 1):
            field_ball1.append(
                sphere(
                    pos=vec(size * sin(2*pi * i1 / a_N) * cos(2 * pi * i / a_N), size *sin(2*pi * i1 / a_N)* sin(2 * pi * i / a_N), size * cos(2*pi * i1 / a_N)) + Q1.pos,
                    radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0)
                )
            )
    for i1 in range(a_N):
        for i in range(0, a_N, 1):
            field_ball2.append(
                sphere(
                    pos=vec(size * sin(2*pi * i1 / a_N) * cos(2 * pi * i / a_N), size *sin(2*pi * i1 / a_N)* sin(2 * pi * i / a_N), size * cos(2*pi * i1 / a_N)) + Q2.pos,
                    radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0)
                )
            )




    #库伦公式,r为距离源电荷的距离，q0为试探电荷的电荷量
    def Force_E(r):
        r1 = r - Q1.pos
        r2 = r - Q2.pos
        force_E1 = k * Q1_charge  / mag2(r1) * norm(r1) #电场力是矢量，最后要乘以r0的方向
        force_E2 = k * Q2_charge  / mag2(r2) * norm(r2)
        return force_E1 + force_E2
    time.sleep(0.2)
    t = 0
    dt = 0.001
    while True:
        # rate(2000)
        #画电场
        for i in field_ball1:
            i.a = norm(Force_E(i.pos))
            i.pos += i.a * dt

        for i in field_ball2:
            i.a = norm(Force_E(i.pos))
            i.pos += i.a * dt






# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    lianggejingdianhedianchangxian()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
