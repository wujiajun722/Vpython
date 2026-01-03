# -*- coding: utf-8 -*- 
# @Time : 2024/1/14 21:15 
# @Author : 吴嘉军 
# @File : 无限长直导线磁感线.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def zhidaoxiancichangxian():
    # 在下面的代码行中使用断点来调试脚本。
    print(f'无限长直导线磁场线')  # 按 Ctrl+F8 切换断点。
    u0 = 4 * pi * 10 ** (-7)
    size = 0.1
    a_N = 4
    b_N = 20
    I = 1

    scene = canvas(title="无限长直导线周围磁场", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000, align="left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 10
    l = cylinder(radius=size, pos=vec(0, 0, -5), axis=vec(0, 0, b_N), color=color.blue)
    arrowdl = arrow(pos=l.pos + l.axis + vec(-1, -1, -0.5) + l.pos, axis=vec(0, 0, 5),color = color.red)
    arrowdl.shaftwidth = 0.1
    labelarr = label(pos=arrowdl.pos, text="电流方向")
    labelarr.xoffset = -10
    labelarr.yoffset = -10
    label_dl = label(pos=l.pos + l.axis)
    label_dl.xoffset = 10
    label_dl.yoffset = 10
    label_dl.text = f"电流大小{I}A"
    label_dl.height = 15
    label_B = label(
        pos = vec(-5,5,0),text = f"直导线周围产生环形磁场，满足右手螺旋定则",height = 20
    )

    field_ball = []
    field_arr = []
    # 毕奥萨伐尔公式积分公式
    def Force_B(r):
        r0 = r - l.pos
        force_B = u0 / (2 * pi) * I / mag(cross(l.axis.norm(), r0)) *norm(cross(l.axis.norm(),r0))  # 磁场是矢量，方向是电流方向与位置矢量的叉乘
        return force_B

    for i in range(0, a_N, 1):
        for j in range(0,b_N,1):
            sphere_i = sphere(
                pos=vec((i) ** 2 + 0.1, 0, j) + l.pos,
                radius=0.01, color=vec(1, 1, 0), make_trail=True)
            sphere_i.a = vec(0, 0, 0)
            arrow_i = arrow(
                pos=sphere_i.pos, axis=sphere_i.a, shaftwidth=0.05
            )
            field_ball.append(sphere_i)
            field_arr.append(arrow_i)


    time.sleep(2)
    dt = 0.001
    while True:
        # rate(2000)
        for i in range(len(field_ball)):
            field_ball[i].a = Force_B(field_ball[i].pos).norm()
            field_ball[i].pos += field_ball[i].a * dt
            field_arr[i].pos = field_ball[i].pos
            field_arr[i].axis = field_ball[i].a * 0.5
            field_ball[i].pos += field_ball[i].a * dt

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    zhidaoxiancichangxian()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
