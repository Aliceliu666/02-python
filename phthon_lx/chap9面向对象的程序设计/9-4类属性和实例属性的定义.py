class Student:

    school='北京xxx教育'  #类属性：定义在类中，方法外的【变量】

    #初始化方法 _init_    定义在类当中的函数称作为方法
    def __init__(self,xm,age): #xm、age是方法的参数，是局部变量;xm、age的作用域在整个_init_方法里
        self.name =xm  # 实例属性：=左侧是实例属性，xm是局部变量，将局部变量的xm赋值给实例属性self.name （进行self打点操作变量）
        self.age=age   #实例属性的名称可以与局部变量名称一致


