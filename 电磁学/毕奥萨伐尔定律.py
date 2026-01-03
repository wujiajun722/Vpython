# -*- coding: utf-8 -*- 
# @Time : 2024/1/14 17:04 
# @Author : 吴嘉军 
# @File : 毕奥萨伐尔定律.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def biaosafaerdinglv():
    # 在下面的代码行中使用断点来调试脚本。
    print(f'毕奥萨伐尔定律')  # 按 Ctrl+F8 切换断点。
    u = 4*pi*10**(-7)
    size = 0.1
    a_N = 10
    I = 1

    gd = Template().get_graph()
    curve_B = gvbars(
        width = 4,label = "磁感应强度",graph = gd
    )
    scene = canvas(title="毕奥萨伐尔定律", center=vec(0, 0, 0), autoscale=False, height=1000, width=1000,align = "left",
                   background=vec(0, 0.7, 0.7))
    scene.range = 10
    dl = cylinder(radius = size,pos = vec(0,0,0),axis = vec(0,0,0.1),color = color.blue)
    dl.l = dl.axis
    arrowdl = arrow(pos = dl.pos + vec(-0.3,-0.3,-0.5),axis = vec(0,0,1))
    labelarr = label(pos = arrowdl.pos,text = "电流方向")
    labelarr.xoffset = -10
    labelarr.yoffset = -10
    label_dl = label(pos = dl.pos)
    label_dl.xoffset = 10
    label_dl.yoffset = 10
    label_dl.text = f"微小的电流元{I}A"
    label_dl.height = 10
    field_ball = []
    field_arr = []

    #
    for i in range(0, a_N, 1):
        sphere_i = sphere(
            pos=vec(0.1*(i)**2 + 0.1, 0,0) + dl.pos,
            radius=0.01, color=vec(1, 1, 0), make_trail=True)
        sphere_i.a = vec(0,0,0)
        arrow_i = arrow(
            pos = sphere_i.pos,axis = sphere_i.a,shaftwidth = 0.02
        )
        field_ball.append(sphere_i)
        field_arr.append(arrow_i)

    #毕奥萨伐尔公式
    def Force_B(r):
        r0 = r - dl.pos
        force_B = u/(4*pi) * I * cross(dl.l,norm(r0)) / mag2(r0) #磁场是矢量，方向是电流方向与位置矢量的叉乘
        return force_B

    time.sleep(2)
    r = vec(0.05,0,0)
    dt = 0.001
    label_B = label(
        pos = vec(-5,5,0),text = f"电流元产生环形磁场B，方向满足右手定则",height = 20
    )


    while True:
        # rate(2000)
        for i in range(len(field_ball)):
            field_ball[i].a = Force_B(field_ball[i].pos).norm()
            field_arr[i].pos = field_ball[i].pos
            field_arr[i].axis = field_ball[i].a*0.5
            field_ball[i].pos += field_ball[i].a * dt





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    biaosafaerdinglv()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
