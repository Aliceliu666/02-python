from lib2to3.pgen2.tokenize import printtoken


class Student:

    school='北京xxx教育'  #类属性：定义在类中，方法外的【变量】

    #初始化方法 _init_    定义在类当中的函数称作为方法
    def __init__(self,xm,age): #xm、age是方法的参数，是局部变量;xm、age的作用域在整个_init_方法里
        self.name=xm  # 实例属性：=左侧是实例属性，xm是局部变量，将局部变量的xm赋值给实例属性self.name （进行self打点操作变量）
        self.age=age   #实例属性的名称可以与局部变量名称一致



    #实例方法：定义在类中的函数，称作为方法，自带一个参数self
    def show(self):
        print(f'我叫{self.name},今年{self.age}岁了')  #实例属性可以在整个类当中使用

 #创建两个人Student类型的对象
stu = Student('lisa', 18)
stu2 = Student('Daniel', 21)
print(stu.name, stu.age)
print(stu2.name, stu2.age)


#为stu2动态绑定一个实例属性
stu2.gender='男'
print(stu2.name, stu2.age, stu2.gender)
stu.gender='女'
print(stu.name, stu.age, stu.gender)

#动态绑定方法
def introduce():
    print('我是一个普通的函数，我被动态绑定成stu2对象的方法')
stu2.fun=introduce #函数的一个赋值；fun是stu2的方法

#调用
stu2.fun()