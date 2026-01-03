# -*- coding: utf-8 -*- 
# @Time : 2024/1/5 11:49 
# @Author : 吴嘉军 
# @File : 模板.py

# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。

from vpython import *
import time

#换向器
class Commutator():
    def __int__(self,width=3,radius=2,thickness=0.1,h = 0.2):
        path = [vec(0, 0, width/2), vec(0, 0, -width/2)]
        half_circle1 = extrusion(shape = shapes.circle(radius=radius,thickness=thickness,angle2=pi),path=path)
        half_circle1.pos.y += h/2
        # ball = sphere(pos = vec(0,0,0),radius = .1)
        half_circle2 = half_circle1.clone()
        half_circle2.rotate(pi,axis=vec(0,0,1),origin=vec(0,0,0))
        # print(commutator1.pos)
        commutator = compound([half_circle1,half_circle2])
        return commutator




class ElectricCircuit():
    def __int__(self,length=6,width = 10):
        power_source = self.add_power_source()
        #导线
        cyl1 = self.add_wire(power_source.pos + vec(0.5, 0, 0),vec(length,0,0))
        cyl2 = self.add_wire(power_source.pos -vec(0.5, 0, 0),vec(-length,0,0))
        cyl3 = self.add_wire(cyl1.pos + cyl1.axis,axis=vec(0,0,-width))
        cly4 = self.add_wire(cyl2.pos + cyl2.axis,axis=cyl3.axis)
        cly5 = self.add_wire(pos=cyl3.pos + cyl3.axis)
        cly5.axis = cly4.pos + cly4.axis - cly5.pos
        return compound([power_source,cyl1,cyl2,cyl3,cly4,cly5])

    def add_power_source(self):
        # 电源
        zhengbox = box(size=vec(0.1, 1, 1), label="正极板", pos=vec(0.5, 0, 0))
        fubox = box(size=vec(0.1, 0.5, 0.5), label="负极板", pos=vec(-0.5, 0, 0))
        power_source = compound([zhengbox,fubox])
        return power_source
    def add_wire(self,pos = vec(1,0,0),axis = vec(1,0,0)):
        cyl = cylinder(pos=pos, axis=axis, radius=0.1)
        return cyl

    def add_part_wire(self,power_source_pos = vec(0,0,0),length = 10,width = 10):
        power_source = self.add_power_source()
        power_source.pos = power_source_pos
        extrusion1 = extrusion(path = [
            power_source.pos + vec(0.5, 0, 0),power_source.pos + vec(0.5, 0, 0)+ vec(length/2,0,0),power_source.pos + vec(length/2,0,0) + vec(0,0,-width)
        ],shape= shapes.circle(radius=0.1))
        extrusion2 = extrusion(path = [
            power_source.pos + vec(-0.5, 0, 0),power_source.pos + vec(-0.5, 0, 0)+ vec(-length/2,0,0),power_source.pos + vec(-length/2,0,0) + vec(0,0,-width)
        ],shape= shapes.circle(radius=0.1))
        arr1 = arrow(pos = power_source_pos + vec(0.5,0,0.5),axis = vec(2,0,0),color = color.red,shaftwidth = 0.1)
        arr2 = arrow(pos = power_source_pos + vec(-2.5,0,0.5),axis = vec(2,0,0),color = color.red,shaftwidth = 0.1)
        return compound([power_source,extrusion1,extrusion2,arr1,arr2])







class InclinedPlane:
    def __int__(self,angle = pi/2,length = 5,width = 4):
        lshape1 = shapes.line(start=(0,0), end=(length,0), np=3)
        linepath = [vec(0, 0, width/2), vec(0, 0, -width/2)]
        floor1 = extrusion(shape=lshape1, path=linepath)
        floor1.rotate(angle=angle,axis=vec(0,0,1),origin=vec(0,0,0))
        floor2 = box(pos = vec(0,0,0),length = 10,width = (width + 1),height = 0.1)
        inclined_plane = compound([floor1,floor2])

        return inclined_plane

class MagneticLine():
    def __int__(self,length = 2):
        cyl = cylinder(pos=vec(0, 0, 0), axis=vec(0, length, 0), radius=0.1)#默认的线，有厚度，厚度为0.1
        arrow1 = pyramid(pos = cyl.pos + cyl.axis,axis = vec(0, 1, 0),length = 0.3,width = 0.3,height = 0.3,color = color.blue)

        box1 = box(pos = vec(0,0,0),axis = vec(.2,0,-.2),length = 0.1,width = 0.4,height = 0.2,color = color.red)
        box2 = box1.clone()
        box2.rotate(angle=pi/2,axis = vec(0,1,0))
        msg = text(pos = arrow1.pos + vec(0.5,0.5,0),text = "B",height = 0.35)
        cyl1 = cylinder(pos=msg.pos, axis=arrow1.pos - msg.pos, radius=0.01)
        magneticline = compound([cyl,arrow1,box1,box2,msg,cyl1],origin = vec(0,0,0))

        return magneticline

class ElectricLine():
    def __int__(self,length = 2):
        cyl = cylinder(pos=vec(0, 0, 0), axis=vec(0, length, 0), radius=0.1)
        arrow1 = pyramid(pos = cyl.pos + cyl.axis,axis = vec(0, 1, 0),length = 0.3,width = 0.3,height = 0.3)

        box1 = box(pos = vec(0,0,0),axis = vec(.2,0,-.2),length = 0.1,width = 0.35,height = 0.2)
        box2 = box1.clone()
        box2.rotate(angle=pi/2,axis = vec(0,1,0))
        msg = text(pos = arrow1.pos + vec(1,1,0),text = "E")
        cyl1 = cylinder(pos = msg.pos,axis = arrow1.pos - msg.pos,radius = 0.02)
        electricline = compound([cyl,arrow1,box1,box2,msg,cyl1],origin = vec(0,0,0))

        return electricline


class Tree:
    def __int__(self):
        cone1 = cone(
            radius = 1.5,pos = vec(0,0,0),axis = vec(0,1.5,0),color = vec(0.1,0.8,0.1)
        )
        cone2 = cone1.clone()
        cone2.pos = vec(0,1.2,0)
        cone2.radius = 0.9
        cone2.axis = vec(0,1,0)
        wood = cylinder(
            pos = vec(0,0,0),axis = vec(0,-2,0),color = vec(0.8,0.54,0.39),radius = 0.5
        )
        tree = compound([cone1,cone2,wood])
        # tree.axis = vec(1,1,1)
        return tree


class Template:
    def __int__(self):
        self.get_scene()
        self.get_floor()
        self.get_tree()
        self.get_msg_origin()
        self.get_rectangular_coordinate_system()
        self.get_point_origin()
        # self.get_ElectricLine()
        # self.get_MagneticLine()


    def get_scene(self):
        scene = canvas(
            width=800, height=600, background=vec(0, 0.7, 0.7), center=vec(0, 7, 0), range=18,align = "left"
        )
        return scene
    def get_floor(self):
        floor = box(length=30, height=0.1, width=10, color=vec(0, 1, 0.5))
        # self.get_tree(floor.length, floor.width)
        return floor
    def get_point_origin(self):
        point_origin = sphere(pos=vec(0, 0, 0), color=color.red, radius=0.3, label="原点")
        return point_origin
    def get_msg_origin(self):
        msg_origin = label(pos=vec(0, -3, 0), box=False, height=20, align="left")
        msg_origin.text = "原点"
        return msg_origin

    def get_tree(self,length = 30,width = 10):
        for i in range(int(length//10 + 1)):
            tree = Tree().__int__()
            tree.pos = vec(10*i + (-length/2),2,-width/2)

    def get_graph(self):
        gd = graph(
            title="关于时间的变化图像", height=500, width=600, xtitle="t(s)", align="left"
        )
        return gd

    def get_rectangular_coordinate_system(self):
        x_shaft = arrow(pos = -vec(10,-10,0),axis = vec(4,0,0),shaftwidth = 0.1)
        y_shaft = arrow(pos = -vec(10,-10,0),axis = vec(0,4,0),shaftwidth = 0.1)
        z_shaft = arrow(pos = -vec(10,-10,0),axis = vec(0,0,4),shaftwidth = 0.1)
        msg_x = label(color = color.red,pos = x_shaft.pos + x_shaft.axis,height = 20,box = False)
        msg_y = label(color = color.red,pos = y_shaft.pos + y_shaft.axis,height = 20,box = False)
        msg_z = label(color = color.red,pos = z_shaft.pos + z_shaft.axis,height = 20,box = False)
        msg_x.text = "x轴"
        msg_y.text = "y轴"
        msg_z.text = "z轴"

    def get_ElectricLine(self):
        electricline = ElectricLine().__int__()
        electricline.pos = vec(-1,3,0)

    def get_MagneticLine(self):
        magneticline = MagneticLine().__int__()
        magneticline.pos = vec(1, 3, 0)

# 按装订区域中的绿色按钮以运行脚本。
if __name__ == '__main__':
    # Template().__int__()
    # tree = Tree().__int__()
    # ElectricLine().__int__()
    # InclinedPlane().__int__()
    # MagneticLine().__int__()
    # ElectricCircuit().add_part_wire(vec(0,0,0),5,10)
    Commutator().__int__()
    while True:
        None

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
