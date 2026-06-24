# 需求：定义的圆类Circle，提供一个属性r(半径)，提供两个方法：计算圆的棉结get_area(self)和周长get_perimeter(self),通过两个方法计算圆的周长
# 和面积并且对计算的结果进行输出，左后从键盘输入半径，创建圆类的对象，并调用计算面积和周长的方法输出面积和周长
class Circle:
    def __init__(self,radius):
        self.radius=radius
    # 计算圆的面积
    def get_area(self):
        area=3.14*self.radius*self.radius
        return area
    # 计算圆的周长
    def get_perimeter(self):
        perimeter=3.14*self.radius*2
        return perimeter

#  创建对象
r=eval(input('请输入圆的半径：'))
c=Circle(r)
# 调用方法
print('圆的面积是：',c.get_area())
print('圆的周长是：',c.get_perimeter())
