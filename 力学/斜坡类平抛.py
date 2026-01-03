# -*- coding: utf-8 -*- 
# @Time : 2024/1/19 11:13 
# @Author : 吴嘉军 
# @File : 斜坡类平抛.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from 模板 import *
def xiepoleipingpao():
    # 在下面的代码行中使用断点来调试脚本。
    cj = Template()
    scene = cj.get_scene()
    scene.range = 18
    scene.width = 1000
    scene.height = 1000
    fl = cj.get_floor()
    fl_color = fl.color
    fl.visible = False
    org = cj.get_point_origin()
    org.visible = False
    cj.get_rectangular_coordinate_system()
    length = 10
    width = 20
    angle = pi / 6
    print(f'斜坡类平抛')  # 按 Ctrl+F8 切换断点。
    inc_p = InclinedPlane().__int__(angle=angle,length=length,width=width)
    inc_p.opacity = 0.5
    inc_p.color = fl_color
    size = 0.2
    ball = sphere(
        pos = vec((length-5.5) * cos(angle),size + 0.02 + (length-5.5) * sin(angle),width/2-0.3),radius = size,make_trail = True
    )
    ball.trail_radius = 0.03
    ball.v = vec(0,0,0)
    ball.a = vec(0,0,0)
    ball.g = vec(0,-9.8,0)
    ball.a_n = vec(0,0,0)
    arrow_a = attach_arrow(ball, "a", scale=.3, shaftwidth=0.1 * size, color=color.yellow)
    arrow_v = attach_arrow(ball, "v", scale=.3, shaftwidth=0.1 * size ,color = color.red)
    arrow_g = attach_arrow(ball, "g",scale=.3, shaftwidth=0.1 * size)
    arrow_an = attach_arrow(ball, "a_n",scale=.3, shaftwidth=0.1 * size)
    v_lab = label(pos=arrow_v.pos + vec(-0.5,0.2,0), text=f"速度 = {round(mag(ball.v), 3)}")
    ag_lab = label(pos=arrow_g.pos + vec(-0.5,0.2,0), text=f"重力 = {round(mag(ball.g), 3)}")
    an_lab = label(pos=arrow_an.pos + vec(-0.5,0.2,0), text=f"支撑力 = {round(mag(ball.a_n), 3)}")
    #小球的速度
    v = 0
    ball.v = vec(v/sin(angle),v/cos(angle),-6)
    ball.m = 1
    a_N = vec(0,0,0)
    gvec = vec(0,-9.8,0)
    a_N.x = -mag(gvec) * cos(angle) * sin(angle)
    a_N.y = mag(gvec) * cos(angle) * cos(angle)
    a_N.z = 0
    dt = 0.0001
    while ball.pos.y >=0:
        arrow_a.stop()
        arrow_an.start()
        arrow_g.start()
        arrow_v.start()
        rate(3000)
        ball.a = a_N + gvec
        ball.g = gvec
        ball.a_n = a_N
        ball.v += ball.a *dt
        ball.pos += ball.v *dt
        v_lab.pos = arrow_v.pos + arrow_v.axis
        v_lab.text = f"速度 = {round(mag(ball.v), 3)}"
        ag_lab.pos = arrow_g.pos + arrow_g.axis
        ag_lab.text = f"重力 = {round(mag(ball.g), 3)}"
        an_lab.pos = arrow_an.pos + arrow_an.axis
        an_lab.text = f"支撑力 = {round(mag(ball.a_n), 3)}"





# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    xiepoleipingpao()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
