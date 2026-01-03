# -*- coding: utf-8 -*- 
# @Time : 2024/1/11 14:07 
# @Author : 吴嘉军 
# @File : 中途分解.py

# 这是一个示例 Python 脚本。


from vpython import *
from 模板 import Template
import time

class CJ(Template):
    def __int__(self):
        super().__int__()
    # 如果不想要原点
    def get_point_origin(self):
        None
    def get_floor(self):
        floor = box(length=30, height=0.1, width=10, color=vec(0, 1, 0.5))
        return floor


def zhongtubaozha():
    # 在下面的代码行中使用断点来调试脚本。
    print('中途分解')  # 按 Ctrl+F8 切换断点。
    cj = CJ()
    # cj.__int__()
    scene =  cj.get_scene()
    scene.center = vec(15,15,15)
    scene.range = 23
    floor = cj.get_floor()
    floor.length = 100
    floor.pos = vec(20,0,0)
    gd1 = cj.get_graph()
    gd1.title = "能量关于时间的变化图像"
    gd2 = cj.get_graph()
    gd2.title = "动量关于时间的变化图像"


    #参数
    length = 1.5
    t0 = 2
    bottom = 0
    m = 0.5
    L = 15
    k = 4
    v = vec(10,0,0)


    box1 = box(length = length,height = length,width = length,color = color.blue,pos = -vec(20,-length/2,0),make_trail = 0,opacity = 1)
    box2 = box(length = length,height = length,width = length,color = color.red,pos = -vec(15,-length/2,0),make_trail = 0,opacity = 1)
    box1_F1 = vec(0,0,0)    #弹簧力
    box1_F2 = vec(0,0,0)    #绳子拉力
    box1.m = m
    box2.m = m
    box2_F1 = vec(0,0,0)    #弹簧力
    box2_F2 = vec(0,0,0)    #绳子拉力
    box1.a = vec(0,0,0)
    box2.a = vec(0,0,0)
    box1_F1_arr = arrow(
        pos = box1.pos,color = color.blue,shaftwidth = 0.1,axis = box1_F1 * 0.05,opacity = 0.5
    )
    box1_F2_arr = arrow(
        pos=box1.pos, color=color.yellow, shaftwidth=0.1, axis=box1_F1 * 0.05,opacity = 0.5
    )
    box2_F1_arr = arrow(
        pos = box2.pos,color = color.red,shaftwidth = 0.1,axis = box2_F1  * 0.05,opacity = 0.5
    )
    box2_F2_arr = arrow(
        pos=box2.pos, color=color.yellow, shaftwidth=0.1, axis=box2_F1 * 0.05,opacity = 0.5
    )
    box1.v = v
    box2.v = v
    #画绳子
    cyl = cylinder(
        radius=0.1, color=color.white,axis = vec(0,0,0),visible = False
    )
    #画弹簧
    spring = helix(
        radius=0.5, color=color.black, axis=vec(0, 0, 0),visible = False
    )
    curve_Ek1 = gcurve(
        graph = gd1,width = 4,color = color.blue,label = "1动能"
    )
    curve_Ek2 = gcurve(
        graph = gd1,width = 4,color = color.red,label = "2动能"
    )
    curve_Ep = gcurve(
        graph = gd1,width = 4,color = color.black,label = "弹性势能"
    )
    curve_E = gcurve(
        graph=gd1, width=4, color=color.yellow, label="机械能"
    )
    curve_P1 = gcurve(
        graph = gd2,width = 4,color = color.blue,label = "1动量"
    )
    curve_P2 = gcurve(
        graph = gd2,width = 4,color = color.red,label = "2动量"
    )
    curve_P = gcurve(
        graph = gd2,width = 4,color = color.yellow,label = "动量和"
    )
    # curve_F = gcurve(
    #     graph = gd2,width = 4,color = color.yellow,label = "力"
    # )

    dt = 0.0004
    t = 0
    time.sleep(3)
    while True:
        rate(5000)
        r = box1.pos-box2.pos
        cyl.pos = box2.pos
        cyl.axis = r
        spring.pos = box2.pos
        spring.axis = r
        detax = (mag(r) - L) / 2
        if bottom == 0 and mag(r) < L or t <= t0:
            spring.visible = True
            box1_F1 = -k * detax * norm(box1.pos-box2.pos)
            box1_F2 = -box1_F1
            box2_F1 = k * detax * norm(box1.pos-box2.pos)
            box2_F2 = -box2_F1

        else:
            #绳子断了之后，如果弹簧恢复到原来长度，弹簧不再施加力的作用
            box1_F1 = vec(0,0,0)
            box2_F1 = vec(0,0,0)
            k = 0
            spring.visible = False
            # #弹簧还在
            # box1_F1 = -k * detax * norm(box1.pos - box2.pos)
            # box1_F2 = -box1_F1
            # box2_F1 = k * detax * norm(box1.pos - box2.pos)
            # box2_F2 = -box2_F1
            # bottom = 0


        #第5秒时候，绳子断掉
        if t >= t0:
            box1_F2 = vec(0,0,0)
            box2_F2 = vec(0,0,0)
            cyl.visible = False



        else:
            cyl.visible = True

        box1.a = (box1_F1 + box1_F2) / box1.m
        box2.a = (box2_F1 + box2_F2) / box2.m
        box1.v += box1.a * dt
        box1.pos += box1.v * dt
        box2.v += box2.a * dt
        box2.pos += box2.v * dt
        # 把力画一下
        box1_F1_arr.pos = box1.pos              #1弹力
        box1_F1_arr.axis = box1_F1 * 0.1
        box2_F1_arr.pos = box2.pos              #2弹力
        box2_F1_arr.axis = box2_F1 * 0.1
        box1_F2_arr.pos = box1.pos              #1绳子拉力
        box1_F2_arr.axis = box1_F2 * 0.1
        box2_F2_arr.pos = box2.pos              #2绳子拉力
        box2_F2_arr.axis = box2_F2 * 0.1
        box1.pos += box1.v * dt
        box2.pos += box2.v * dt

        curve_Ek1.plot(pos = (t,1/2 * box1.m * mag2(box1.v)))
        curve_Ek2.plot(pos = (t,1/2 * box2.m * mag2(box2.v)))
        curve_Ep.plot(pos = (t,1/2 * k * detax**2))
        curve_E.plot(pos = (t,1/2 * box1.m * mag2(box1.v) + 1/2 * box2.m * mag2(box2.v) + 1/2 * k * detax**2))

        curve_P1.plot(pos=(t,(box1.m * box1.v.x)))
        curve_P2.plot(pos=(t,(box2.m * box2.v.x)))
        curve_P.plot(pos = (t, (box1.m * box1.v.x) + (box2.m * box2.v.x)))
        # curve_F.plot(pos = (t,mag(box1_F1)))
        t += dt
        if t>=10:
            break



# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
        zhongtubaozha()
        while True:
            None


# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
