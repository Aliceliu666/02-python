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


# 创建 Doctor 继承 Person
class Doctor(Person):
    # 编写舒初始化方法
    def __init__(self,name,age,department):
        super().__init__(name,age)
        self.department = department

# 创建Student子类对象
stu=Student('lily',17,'001')
stu.show()
# 创建Doctor子类对象
doc=Doctor('lisa',33,'普外')
doc.show()

