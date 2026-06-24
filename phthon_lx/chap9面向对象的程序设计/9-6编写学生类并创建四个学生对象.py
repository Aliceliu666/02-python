class Student:

    school='北京xxx教育'  #类属性：定义在类中，方法外的【变量】

    #初始化方法 _init_    定义在类当中的函数称作为方法
    def __init__(self,xm,age): #xm、age是方法的参数，是局部变量;xm、age的作用域在整个_init_方法里
        self.name=xm  # 实例属性：=左侧是实例属性，xm是局部变量，将局部变量的xm赋值给实例属性self.name （进行self打点操作变量）
        self.age=age   #实例属性的名称可以与局部变量名称一致



    #实例方法：定义在类中的函数，称作为方法，自带一个参数self
    def show(self):
        print(f'我叫{self.name},今年{self.age}岁了')  #实例属性可以在整个类当中使用

    # 根据图纸可以创建N多个对象
stu=Student('lisa',18)
stu2=Student('lily',21)
stu3=Student('Alice',19)
stu4=Student('Daniel',17)  #等号的右侧都是Student-->创建四个学生对象

print(type(stu))
print(type(stu2))
print(type(stu3))
print(type(stu4))

Student.school='学习python' #给school类的属性赋值

#将学生列表存储到列表中
lst=[stu,stu2,stu3,stu4]  #列表中的元素是Student类的对象（与存四个字符串是一样的）

#遍历类对象
for item in lst:  #item是列表中的元素，是Student类的对象
    item.show()   #对象名打点调用实例方法

