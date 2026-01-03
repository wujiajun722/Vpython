# -*- coding: utf-8 -*- 
# @Time : 2024/1/17 19:48 
# @Author : 吴嘉军 
# @File : test.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。
from vpython import *


my_box = box(pos=vector(0,0,0), size=vector(1,1,1), color=color.red)
# Dropdown Menu – Color Selection
scene.append_to_caption('Box Color\n')
def Menu(m):
    if m.selected == "red":
        my_box.color = color.red
    elif m.selected == "blue":
        my_box.color = color.blue
    else:
        my_box.color = color.green
menu( choices=['red' ,'blue', 'green'], bind=Menu )
scene.append_to_caption('\n\n')
        # Sliders – Box Position
scene.append_to_caption('Box Position\n\n')
def Pos_x(x):
    my_box.pos.x = x.value
scene.append_to_caption('X: ')
slider( bind=Pos_x, min=-1, max=1, step=0.001, value=0)
scene.append_to_caption('\n\n')
def Pos_y(y):
    my_box.pos.y = y.value
scene.append_to_caption('Y: ')
slider( bind=Pos_y ,min=-1, max=1, step=0.001, value=0)
scene.append_to_caption('\n\n')
def Pos_z(z):
    my_box.pos.z = z.value
scene.append_to_caption('Z: ')
slider( bind=Pos_z ,min=-1, max=1, step=0.001, value=0)
scene.append_to_caption('\n\n')

# Button - Reset
def Reset():
    my_box.pos=vector(0,0,0)
    my_box.size=vector(1,1,1)
    my_box.color=color.red
button(bind=Reset, text="Reset")
scene.append_to_caption('     ')