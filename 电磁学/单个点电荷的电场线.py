# -*- coding: utf-8 -*- 
# @Time : 2024/1/10 21:46 
# @Author : 吴嘉军 
# @File : 单个点电荷的电场线.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
# from vpython import *
import time
from 模板 import *



def dianchangxian():
    # 在下面的代码行中使用断点来调试脚本。
    #参数
    k = 9*10**9
    size = 0.1
    a_N = 10
    dt = 0.001
    Q1_charge = 10**(-5)
    m = 100


    #画图
    scene = canvas(title = "单个点电荷的电场线",center = vec(0,0,0),autoscale = False,height = 1000,width = 1000,background = vec(0,0.7,0.7))
    scene.range = 0.35
    Q1 = sphere(
        pos = vec(0,0,0),radius = size,color = color.blue
    )
    field_ball = []

    # #立体图
    # for i1 in range(a_N):
    #     for i in range(0, a_N, 1):
    #         field_ball.append(
    #             sphere(
    #                 pos=vec(size * sin(2*pi * i1 / a_N) * cos(2 * pi * i / a_N), size *sin(2*pi * i1 / a_N)* sin(2 * pi * i / a_N), size * cos(2*pi * i1 / a_N)) + Q1.pos,
    #                 radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0)
    #             )
    #         )

    # 平面图
    for i in range(0, a_N, 1):
        field_ball.append(
            sphere(
                pos=vec(size * cos(2 * pi * i / a_N), size * sin(2 * pi * i / a_N), 0) + Q1.pos,
                radius=0.01, color=vec(1, 1, 0), make_trail=True, v=vec(0, 0, 0)
            )
        )



    #库伦公式,r为距离源电荷的距离，q0为试探电荷的电荷量
    def Force_E(r,Q1_charge):
        r0 = r - Q1.pos
        force_E = k * Q1_charge / mag2(r0) * norm(r0) #电场力是矢量，最后要乘以r0的方向
        return force_E
    time.sleep(2)
    t = 0
    dt = 0.0001
    while True:
        rate(2000)
        for i in field_ball:
            i.a = Force_E(i.pos, 10**-5).norm()
            i.pos += i.a * dt


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    dianchangxian()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
