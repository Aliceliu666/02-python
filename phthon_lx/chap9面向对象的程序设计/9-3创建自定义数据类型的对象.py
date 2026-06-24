#类类似于一个模板一张图纸，没有一个具体的对象，需要创建自定义创建类的对象
# 编写一个Person
class Person():
    pass

# 编写一个Animal类
class Animal:   #类名后面的括号可以省略
    pass


#创建类的对象  语法： 对象名=类名()

#创建Person类型的对象
lily=Person()
alice=Person()
print(type(lily))

dog=Animal()
cat=Animal()
print(type(cat))
