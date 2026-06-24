class Student():

    def __init__(self,name,gender):
        self.name = name
        self.__gender = gender  # self.__gender私有的实例属性

     # 使用@property修改方法，将方法改成属性使用
    @property
    def gender(self):
        return self.__gender

    #将gender属性设置为可写的属性
    @gender.setter
    def gender(self,value):
        if value != '男' and value != '女':
            print('性别有误，已将性别默认设置为男')
            self.__gender = '男'
        else:
            self.__gender = value

stu=Student('Daniel','男')
print(stu.name,'的性别是：',stu.gender)   # stu.gender回去执行stu.gender()


# 修改属性值
# stu.gender='女'  #AttributeError: can't set attribute
stu.gender='其他'
print(stu.name,'的性别是：',stu.gender)
