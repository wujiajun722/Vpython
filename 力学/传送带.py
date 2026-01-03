# -*- coding: utf-8 -*- 
# @Time : 2024/1/6 15:17 
# @Author : 吴嘉军 
# @File : 传送带.py

from vpython import *
import time
from 模板 import Template



class CJ(Template):
    def __int__(self):
        super().__int__()


    def get_floor(self):
        None
    def get_scene(self):
        scene = canvas(
            width=1000, height=1000, background=vec(0.6, 0.6, 0.6), align="left", center=vec(5, 7, 0), range=25
        )

    def get_point_origin(self):
        point_origin = sphere(visible = False, pos=vec(0, 0, 0), color=color.red, radius=0.3, label="原点")
        return point_origin


def chuansongdai():
    # 在下面的代码行中使用断点来调试脚本。
    print('传送带')

    cj = CJ()
    cj.__int__()
    floor = box(
            visible = True,length = 40,height = 0.2,width = 10,color = color.blue,pos = vec(-15,0,0)
        )

    origin = cj.get_point_origin()
    # origin.visible = False

    radius = 2
    drag = 0.5
    m = 10
    gvec = vec(0,-9.8,0)
    v = vec(10,0,0)
    floor.v = v
    Fn = vec(0,0,0)

    ball = box(pos = vec(0,radius + floor.height/2 + 3,0),length = radius,width = radius,height = radius,make_trail = True,trail_radius = 0.05,trail_color = color.red)
    ball.m = m
    ball.v = vec(12,0,0)
    F_arrow = arrow(pos =ball.pos + vec(-4, 0, 0), axis = vec(0, 0, 0), color = color.red, shaftwidth = 0.5)
    v_arrow = arrow(pos = ball.pos + vec(-8,0,0),axis = vec(0,0,0),color = color.yellow,shaftwidth = 0.5)
    msg_floor = label(pos=vec(0, 20, 0), height = 40, color = color.black)
    msg_F = label(pos=F_arrow.axis + vec(0, -2, 0), height = 25, color = color.red, box = False)
    msg_v = label(pos=vec(0,0,0), height = 25, color = color.yellow,box = False)
    dt = 0.0001
    t = 0
    gd = cj.get_graph()
    curve_F = gcurve(
        graph = gd,color = color.red,radius = 0.4,label = "摩擦力"
    )
    curve_v = gcurve(
        graph = gd,color = color.blue,radius = .4,label = "速度"
    )
    bottom = 0
    time.sleep(2)
    while True:
        rate(2000)

        msg_F.pos = F_arrow.axis + F_arrow.pos + vec(0, -2, 0)
        msg_v.pos = v_arrow.axis + v_arrow.pos + vec(0,-2,0)
        floor.pos += floor.v * dt
        if abs(ball.v.x - floor.v.x)>0.001:
            #小球与传送带有相对运动速度

            if ball.pos.y <= radius/2 + floor.height/2:
                # print("发生碰撞")
                if ball.v.x > floor.v.x:
                    #球的速度大，摩擦力向后
                    F = mag(m * gvec) * drag * norm(vec(-1, 0, 0))
                    ball.v.y = 0
                else:
                    if ball.v.x < floor.v.x:
                    #摩擦力向前
                        F = mag(m * gvec) * drag * norm(vec(1, 0, 0))
                        ball.v.y = 0

                Fn = m * (-gvec)
                ball.a = F / ball.m + gvec + Fn / ball.m
                F_arrow.pos = ball.pos + vec(0, -4, 0)
                F_arrow.axis = F*.1
                ball.v += ball.a * dt
                v_arrow.pos = ball.pos + vec(0, 4, 0)
                v_arrow.axis = ball.v
            else:
                # print("没有碰撞")
                F = vec(0,0,0)
                Fn = vec(0,0,0)
                #摩擦力
                ball.a = F / ball.m + gvec + Fn / ball.m
                F_arrow.pos = ball.pos + vec(-4, 0, 0)
                F_arrow.axis = F*.1
                ball.v += ball.a * dt
                v_arrow.pos = ball.pos + vec(4, 0, 0)
                v_arrow.axis = ball.v

            ball.pos += ball.v *dt
        else:
            #没有相对运动速度
            bottom = 1
            F = vec(0,0,0)
            ball.a = F / ball.m + gvec + Fn / ball.m
            ball.v += ball.a * dt
            ball.pos += ball.v * dt
            v_arrow.pos = ball.pos + vec(0,4,0)
            v_arrow.axis = ball.v
            F_arrow.pos = ball.pos + vec(0, -4, 0)
            F_arrow.axis = F*.1
        msg_F.text = f"木块受到摩擦力为{mag(F)}"
        msg_v.text = f"木块的速度为{round(mag(ball.v),0)}"
        msg_floor.text = f"传送带速度为{mag(floor.v)}"
        t += dt
        curve_F.plot(pos = (t, F.x))
        curve_v.plot(pos = (t,mag(ball.v)))





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    chuansongdai()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
