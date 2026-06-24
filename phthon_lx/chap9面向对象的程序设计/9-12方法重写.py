class Person:  #父类默认继承object类
    def __init__(self,name,age):
        self._name = name
        self.__age = age
    def show(self): #定义实例方法
        print(f'大家号，我叫{self._name}，今年{self.__age}岁了')

#创建Student类继承Person
class Student(Person):
    # 编写舒初始化方法
     def __init__(self,name,age,stu_no):  # name和age参数在父类中已有，可以调用父类的
        super().__init__(name,age)  # super()调用父类的初始化方法
        self.stu_no = stu_no  # 对学号进行赋值

     def show(self):
         # 调用父类中的语法
         super().show() #调用父类中的show方法
         print(f'我来自xx大学，我的学号是{self.stu_no}')



# 创建 Doctor 继承 Person
class Doctor(Person):
    # 编写初始化方法
    def __init__(self,name,age,department):
        super().__init__(name,age)
        self.department = department
    def show(self):
        super().show() #调用父类中的show方法
        print(f'我来自xx医院的{self.department}科')

# 创建Student子类对象
stu=Student('lily',17,'001')
stu.show()  # 调用子类的show方法
# 创建Doctor子类对象
doc=Doctor('lisa',33,'普外')
doc.show()  # 调用子类的show方法

