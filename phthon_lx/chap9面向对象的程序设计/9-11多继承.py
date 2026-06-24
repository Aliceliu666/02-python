class  FatherA:
    def __init__(self,name):
        self.name=name

    def showA(self):
        print('父类A中的方法')

class FatherB:
    def __init__(self,age):
        self.age=age

    def showB(self):
        print('父类B中的方法')

class Son(FatherA,FatherB):
    def __init__(self,name,age,gender):

        # 调用两个父类的初始化数据
        FatherA.__init__(self,name)
        FatherB.__init__(self,age)
        self.gender=gender # 给gender赋值

# 创建子类的对象
son=Son('lily',27,'女')
son.showA()
son.showB()