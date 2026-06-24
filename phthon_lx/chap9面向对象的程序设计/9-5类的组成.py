import self


class Student:

    school='北京xxx教育'  #类属性：定义在类中，方法外的【变量】

    #初始化方法 _init_    定义在类当中的函数称作为方法
    def __init__(self,xm,age): #xm、age是方法的参数，是局部变量;xm、age的作用域在整个_init_方法里
        self.name=xm  # 实例属性：=左侧是实例属性，xm是局部变量，将局部变量的xm赋值给实例属性self.name （进行self打点操作变量）
        self.age=age   #实例属性的名称可以与局部变量名称一致



    #实例方法：定义在类中的函数，称作为方法，自带一个参数self
    def show(self):
        print(f'我叫{self.name},今年{self.age}岁了')  #实例属性可以在整个类当中使用


    #静态方法
    @staticmethod
    def sm():
        #print(self.name)
        #self.show()
        print('这是一个静态方法，在静态方法中不能调用实例属性也不能调用实例方法')

    #类方法
    @classmethod
    def cm(cls):  #cls是class的简写
        #print(self.name)
        #self.show()
        print('这是一个静态方法，在静态方法中不能调用实例属性也不能调用实例方法')


#创建类的对象
s=Student('lily',18)  #_init_方法中有两个形式参数，所以传了两个参数；self是自带的参数，无需手动传入


print(s.name,s.age)    #实例属性：使用对象名进行打点调用

print(Student.school)  #类属性，直接使用类名打点调用

s.show()   #实例方法，使用对象进行打点调用
Student.sm()  #静态方法：@staticmethod，直接使用类名打点调用
Student.cm()  #类方法，@classmethod，直接使用类名打点调用


s.show()
s.sm()
s.cm()