class Student():
#    首位双下划线
    def __init__(self,name,age,gender):
        self._name = name # self._name受保护的的，只能本类或子类使用
        self.__age = age  # self.__age表示私有的，只能类本身访问
        self.gender = gender #普通实例属性，类的内部和外部及子类都可以访问


    def _fun1(self): #受保护的
        print('子类及本身可以访问')

    def __fun2(self):  #私有的
        print('只能定义的类本身访问')

    def show(self):  #普通的实例方法
        self._fun1() # 类本身访问受保护的方法
        self.__fun2() # 类本身访问私有的方法
        print(self._name) # 受保护的实例属性
        print(self.__age) # 私有的实例属性


# 创建一个学生类的对象
stu=Student('LILY',20,'女')

# 类的外部
print(stu._name)
#print(self.__age) #print(self.__age)NameError: name 'self' is not defined

#调用被保护的实例方法
stu._fun1()  # 子类及本身可以访问
#stu.__fun2 #  AttributeError: 'Student' object has no attribute '__fun2'

# 私有的实例属性和方法是真的不能访问吗？
print(stu._Student__age)

stu._Student__fun2()

print(dir(stu)) #dir() 可以查询到stu这个对象中所有的属性和方法


