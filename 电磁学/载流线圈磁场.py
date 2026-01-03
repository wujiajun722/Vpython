# -*- coding: utf-8 -*- 
# @Time : 2024/1/18 19:25
# @Author : 吴嘉军 
# @File : 载流线圈磁场.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def zailiuxianquancichang():
    # 在下面的代码行中使用断点来调试脚本。
    print(f'载流线圈磁场')  # 按 Ctrl+F8 切换断点。
    u = 4 * pi * 10 ** (-7)
    size = 0.1
    N = 32
    dl_list = []
    a_N = 3
    I = 1
    field_ball = []
    field_arr = []
    scene = canvas(title="载流线圈磁场", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000, align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 10
    circle = ring(pos = vec(0, 0, 0), axis = vec(0, 0, 1), radius = 5, thickness = 0.1)

    for i in range(0, N, 1):
        dl = cylinder(radius=size, pos=vec(0, 0, 0) + vec(circle.radius * cos(2 * pi * i / N), circle.radius * sin(2 * pi * i / N), 0), axis=vec(0, 0, 0.1), color=color.blue)
        dl.axis = cross((dl.pos - vec(0,0,0)).norm(),dl.axis)
        dl_list.append(dl)
        arrowdl = arrow(pos=dl.pos *1.1, axis=dl.axis * 10,color = color.red)
        for i in range(0, a_N, 1):
            sphere_i = sphere(
                radius=0.01, color=vec(1, 1, 0), make_trail=True)
            sphere_i.a = vec(0, 0, 0)
            #画平面图
            sphere_i.pos.y = 0
            #画立体图
            # sphere_i.pos.y = dl.pos.y * (0.7 * i) ** 2
            sphere_i.pos.x = dl.pos.x * (0.7 * i) ** 2
            arrow_i = arrow(
                pos=sphere_i.pos, axis=sphere_i.a, shaftwidth=0.02
            )
            field_ball.append(sphere_i)
            field_arr.append(arrow_i)

    labelarr = label(pos=arrowdl.pos, text="电流方向")
    labelarr.xoffset = -10
    labelarr.yoffset = -10
    label_dl = label(pos = dl.pos)
    label_dl.xoffset = 10
    label_dl.yoffset = 10
    label_dl.text = f"电流{I}A"
    label_dl.height = 20

    #毕奥萨伐尔公式
    def Force_B(r):
        # r0 = circle - dl.pos
        # force_B = u/(4*pi) * I * cross(dl.l,norm(r0)) / mag2(r0) #磁场是矢量，方向是电流方向与位置矢量的叉乘
        # return force_B


        force_B = vec(0,0,0)
        for i in range(len(dl_list)):
            r0 = r - dl_list[i].pos
            force_B += u / (4 * pi) * I * cross(dl_list[i].axis, norm(r0)) / mag2(r0)  # 磁场是矢量，方向是电流方向与位置矢量的叉乘
        return force_B

    time.sleep(2)
    dt = 0.04
    while True:
        # rate(2000000)
        for i in range(len(field_ball)):

            forceB = vec(0,0,0)
            forceB = Force_B(field_ball[i].pos).norm()
            field_ball[i].a = forceB.norm()
            # field_arr[i].pos = field_ball[i].pos
            # field_arr[i].axis = field_ball[i].a*0.5
            field_ball[i].pos += field_ball[i].a * dt


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    zailiuxianquancichang()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
