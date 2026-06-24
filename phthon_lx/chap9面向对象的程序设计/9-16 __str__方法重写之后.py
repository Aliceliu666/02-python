class Person(object):
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # 方法重写
    def __str__(self):
        return '这是一个人类，具有name和age两个实例属性' #返回值是一个字符串




# 创建Person类的对象
per=Person('lily',21) #创建对象的时候会自动调用__init__()方法
print(per)  # __str__方法重写后，不再输出内存地址， 而是输出对象，它实际上是调用__str__方法
print(per.__str__())  # 手动调用
