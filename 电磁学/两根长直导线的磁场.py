# -*- coding: utf-8 -*- 
# @Time : 2024/1/16 19:53 
# @Author : 吴嘉军 
# @File : 两根长直导线的磁场.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def lianggenchangzhidaoxian(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。

    u = 4 * pi * 10 ** (-7)
    size = 0.1
    a_N = 15
    I = 1

    gd = Template().get_graph()
    scene = canvas(title="两根长直导线产生的磁场", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000, align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 10
    dl1 = cylinder(radius=size,axis=vec(0, 0, 6), color=color.blue)
    dl1.l = vec(0,0,-0.1)
    dl2 = dl1.clone()
    dl2.l = vec(0,0,0.1)
    dl2.pos = vec(5.5,0,-3)
    dl1.pos = vec(-5.5,0,-3)

    arrowdl = arrow(pos=dl1.pos + vec(-0.3, -0.3, -0.5), axis=vec(0, 0, 20*dl1.l.z),color = color.red)
    labelarr = label(pos=arrowdl.pos, text="电流方向")
    labelarr.xoffset = -10
    labelarr.yoffset = -10
    label_dl = label(pos=dl1.pos)
    label_dl.xoffset = 10
    label_dl.yoffset = 10
    label_dl.text = f"微小的电流元{I}A"
    label_dl.height = 15
    arrowdl2 = arrow(pos=dl2.pos + vec(-0.3, -0.3, -0.5), axis=vec(0, 0, 20*dl2.l.z))
    labelarr2 = label(pos=arrowdl2.pos, text="电流方向")
    labelarr2.xoffset = -10
    labelarr2.yoffset = -10
    label_dl = label(pos=dl2.pos)
    label_dl.xoffset = 10
    label_dl.yoffset = 10
    label_dl.text = f"微小的电流元{I}A"
    label_dl.height = 15


    field_ball1 = []
    field_arr1 = []
    for i in range(0, a_N, 1):
        sphere_i = sphere(
            pos=vec( (0.3 *(-i)) ** 3 - 0.05, 0, 0) + dl1.pos,
            radius=0.01, color=vec(1, 1, 0), make_trail=True)
        sphere_i.a = vec(0, 0, 0)
        arrow_i = arrow(
            pos=sphere_i.pos, axis=sphere_i.a, shaftwidth=0.02
        )
        field_ball1.append(sphere_i)
        field_arr1.append(arrow_i)

    field_ball2 = []
    field_arr2 = []
    for i in range(0, a_N, 1):
        sphere_i = sphere(
            pos=vec(((0.3 * i) ** 3 + 0.05), 0, 0) + dl2.pos,
            radius=0.01, color=vec(1, 1, 0), make_trail=True)
        sphere_i.a = vec(0, 0, 0)
        arrow_i = arrow(
            pos=sphere_i.pos, axis=sphere_i.a, shaftwidth=0.02
        )
        field_ball2.append(sphere_i)
        field_arr2.append(arrow_i)

    # 毕奥萨伐尔公式
    def Force_B(r1):
        r01 = r1 - dl1.pos
        force_B1 = u / (4 * pi) * I * cross(dl1.l, norm(r01)) / mag2(r01)  # 磁场是矢量，方向是电流方向与位置矢量的叉乘
        r02 = r1 - dl2.pos
        force_B2 = u / (4 * pi) * I * cross(dl2.l, norm(r02)) / mag2(r02)  # 磁场是矢量，方向是电流方向与位置矢量的叉乘
        return force_B1 + force_B2

    time.sleep(2)
    r = vec(0.05, 0, 0)
    dt = 0.001


    while True:
        # rate(2000)
        for i in range(len(field_ball1)):
            field_ball1[i].a = Force_B(field_ball1[i].pos).norm()
            # field_arr1[i].pos = field_ball1[i].pos
            # field_arr1[i].axis = field_ball1[i].a * 0.5
            field_ball1[i].pos += field_ball1[i].a * dt

            field_ball2[i].a = Force_B(field_ball2[i].pos).norm()
            field_ball2[i].pos += field_ball2[i].a * dt


# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    lianggenchangzhidaoxian('两根长直导线的磁场')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
