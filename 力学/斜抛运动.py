# -*- coding: utf-8 -*- 
# @Time : 2023/12/31 10:44 
# @Author : 吴嘉军 
# @File : 斜抛运动.py
import sys

from vpython import *
import time

#定义一些常量
g = 9.8
size = 0.25
drag = 0.3      #空气阻力
rx = 0          #水平位移
distance = 0    #路径长度
height = 0      #小球到达的最高点
m = 1           #物体质量
v = 0           #速度大小

#画一个幕布
scene = canvas(
    width = 800,height = 600,range = 18,center = vec(0,3,0),background = vec(0.6,0.6,0),align = "left",
)

#画一个地板
floor = box(
    length = 30,width = 10,height = 0.05,opacity = 0.5,pos = vec(0,0,0),color = vec(0,0.8,0.3)
)

#画一个小球,小球运动的路径要保留下来
ball = sphere(
    radius = size,color = color.red,opacity = 0.7,make_trail = True,trail_radius = 0.03
)

#写三个标签,不要外框,写成三行
msg1 = label(pos = vec(-15,11,0),box = True,height = 30,align = "left")
msg2 = label(pos = vec(-15,9,0),box = False,height = 30,align = "left")
msg3 = label(pos = vec(-15,7,0),box = False,height = 30,align = "left")

#画一个坐标，v-t直角坐标
gd1 = graph(
    title = "v-t",height = 500,width = 600,xtitle = "t(s)",ytitle = "v(m/s)",align = "left"
)
#再画一个直角坐标，动能关于时间的坐标
gd2 = graph(
    title = "动能重力势能关于时间的变化图像",height = 500,width = 600,xtitle = "t(s)",ytitle = "E(J)",align = "left"
)

#先在gd1坐标里面画曲线
curve_v = gcurve(graph = gd1,color = color.red,width = 4)

#先在gd2坐标里面画曲线,动能，重力势能，机械能
curve_Ek = gcurve(graph = gd2,color = color.red,width = 4,label = "动能")
curve_Ep = gcurve(graph = gd2,color = color.blue,width = 4,label = "重力势能")
curve_E = gcurve(graph = gd2,color = color.black,width = 4,label = "机械能")

#定义时间
t = 0
dt = 0.0003
ball.pos = vec(-15,size,0)

#定义小球的速度，斜抛，我们速度定义为大小10，方向45度
theta = pi/4
ball.v = vec(0,10,0) #竖直上抛运动
ball.v = vec(10*cos(theta),10*sin(theta),0)
count = 0

#给小球的速度画上箭头
v_arrow = arrow(color = color.blue,shaftwidth = 0.05)
v_arrow.pos = ball.pos
v_arrow.axis = 0.2*ball.v



time.sleep(2)
while count<3:
    rate(2000)
    ball.pos = ball.pos + ball.v*dt
    ball.v = ball.v-vec(0,g,0)*dt
    v = mag(ball.v)     #mag()是专门计算向量模长的函数
    h = ball.pos.y

    #小球的速度实时更新，一直跟着小球
    v_arrow.pos = ball.pos
    v_arrow.axis = 0.2 * ball.v

    # 小球碰撞地面
    distance += v*dt
    if ball.pos.y<=size and ball.v.y<0:
        ball.v.y = -ball.v.y
        count += 1
    if ball.pos.y > height:
        height = ball.pos.y
    rx = ball.pos.x + 15

    text1 = "路径长度为：" + str(round(distance,3))
    text2 = "最大高度为：" + str(round(height,3))
    text3 = "水平位移为：" + str(round(rx,3))
    msg1.text = text1
    msg2.text = text2
    msg3.text = text3



    curve_v.plot(pos = (t,v))     #mag(),求向量的模长
    curve_Ek.plot(pos = (t,(1/2)*m*v**2))    #计算动能
    curve_Ep.plot(pos = (t,m*g*h))    #计算重力势能
    curve_E.plot(pos = (t,m*g*h + (1/2)*m*v**2))    #计算机械能
    t += dt

