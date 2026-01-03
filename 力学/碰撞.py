# -*- coding: utf-8 -*- 
# @Time : 2024/1/1 12:11 
# @Author : 吴嘉军 
# @File : 碰撞.py

#这里的碰撞，既可以包括弹性碰撞，也可以包括非弹性碰撞，既可以包含一维碰撞，也可以包含二维碰撞


from vpython import *
import time
#单位质量
m0 = 1
size = 1
# v = vec(3,0,0)

scene = canvas(
    width = 800,height = 600,align = "left",background = vec(0.6,0.6,0),
)

floor = box(
    width = 10,length = 30,color = vec(0,0.8,0.2),height = 0.3,opacity = 0.5
)

ball1 = sphere(
    radius = size,pos = vec(0,size + floor.height/2,0),opacity = 0.5,color = color.red,make_trail = True,trail_radius = 0.1
)

ball2 = sphere(
    radius = size,pos = vec(-15,size + floor.height/2,-1),opacity = 0.5,color = color.blue,make_trail = True,trail_radius = 0.1
)

# #ball1为被撞小球,
ball1.v = vec(0,0,0)
ball1.m = m0
#ball2为撞击小球
ball2.v = vec(3,0,0)
ball2.m = m0

#非弹性碰撞，类似与子弹打击木块，子弹穿透木块
# ball1.v = vec(0,0,0)
# ball1.m = 10*m0
# #ball2为撞击小球
# ball2.v = vec(30,0,0)
# ball2.m = m0



time.sleep(5)
t = 0
dt = 0.001
F = vec(0,0,0)

gd1 = graph(
    title = "速度随时间的变化图像",xtitle = "t(s)",ytitle = "v(m/s)",width = 500,height = 600,align = "left"
)

gd2 = graph(
    title = "力随时间变化图像",xtitle = "t(s)",ytitle = "F(N)",width = 500,height = 600,align = "left"
)

gd3 = graph(
    title = "动能随时间的变化图象",xtitle = "t(s)",ytitle = "Ek",width = 500,height = 600,align = "left"
)

gd4 = graph(
    title = "动量随时间的变化图象",xtitle = "t(s)",ytitle = "P",width = 500,height = 600,align = "left"
)

curve_v1 = gcurve(
    graph = gd1,color = color.yellow,width = 4,label = "球1"
)
curve_v2 = gcurve(
    graph = gd1,color = color.green,width = 4,label = "球2"
)

curve_F = gcurve(
    graph = gd2,color = color.red,width = 4,label = "相互作用力"
)

curve_Ek1 = gcurve(
    graph = gd3,color = color.black,width = 4,label = "球1动能"
)
curve_Ek2 = gcurve(
    graph = gd3,color = color.blue,width = 4,label = "球2动能"
)
curve_Ek_total = gcurve(
    graph = gd3,color = color.magenta,width = 4,label = "总动能"
)

curve_P1 = gcurve(
    graph = gd4,color = color.orange,width = 4,label = "球1动量"
)

curve_P2 = gcurve(
    graph = gd4,color = color.yellow,width = 4,label = "球2动量"
)

curve_P_total = gcurve(
    graph = gd4,color = color.purple,width = 4,label = "总动量"
)

v_arrow1 = arrow(color = color.blue,shaftwidth = 0.2)
v_arrow1.pos = ball1.pos
v_arrow1.axis = 2*ball1.v

v_arrow2 = arrow(color = color.black,shaftwidth = 0.2)
v_arrow2.pos = ball2.pos
v_arrow2.axis = 2*ball2.v


while True:
    rate(3000)
    ball1.pos += ball1.v*dt
    ball2.pos += ball2.v*dt
    ball1.v = F / ball1.m * dt + ball1.v
    ball2.v = -F / ball2.m * dt + ball2.v

    v_arrow1.pos = ball1.pos
    v_arrow1.axis = 2 * ball1.v
    v_arrow2.pos = ball2.pos
    v_arrow2.axis = 2 * ball2.v


    curve_v1.plot(pos=(t, mag(ball1.v)))
    curve_v2.plot(pos=(t, mag(ball2.v)))
    curve_F.plot(pos = (t,mag(F)))

    curve_Ek1.plot(pos = (t,(1/2)*ball1.m*mag(ball1.v)**2))
    curve_Ek2.plot(pos = (t,(1/2)*ball2.m*mag(ball2.v)**2))
    curve_Ek_total.plot(pos = (t,(1/2)*ball1.m*mag(ball1.v)**2 + (1/2)*ball2.m*mag(ball2.v)**2))

    curve_P1.plot(pos=(t, mag(ball1.m * ball1.v)))
    curve_P2.plot(pos=(t, mag(ball2.m * ball2.v)))
    curve_P_total.plot(pos=(t, mag(ball1.m * ball1.v + ball2.m * ball2.v)))


    if mag(ball1.pos-ball2.pos) <  size*2:
        print("发生碰撞")

        #一维碰撞的原始代码
        # F = vec(10,0,0) * (2*size-mag(ball1.pos-ball2.pos))


        # #碰撞时候的力，各个方向的分量的等于合力在各个方向上的投影，即F.x=F*cos（x轴与相对位置的夹角）
        F.x = 10 * (2*size-mag(ball1.pos-ball2.pos)) * (ball1.pos-ball2.pos).x/mag(ball1.pos-ball2.pos)
        F.y = 10 * (2*size-mag(ball1.pos-ball2.pos)) * (ball1.pos-ball2.pos).y/mag(ball1.pos-ball2.pos)
        F.z = 10 * (2*size-mag(ball1.pos-ball2.pos)) * (ball1.pos-ball2.pos).z/mag(ball1.pos-ball2.pos)
        # break
    else:
        F = vec(0, 0, 0)
    t += dt