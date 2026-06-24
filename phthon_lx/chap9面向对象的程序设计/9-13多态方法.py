class Person:
    def eat(self):
        print('人吃五谷杂粮')


class Cat:
    def eat(self):
        print('猫爱吃鱼')

class Dog():
    def eat(self):
        print('狗爱啃骨头')


# 三个类当中都有一个同名方法 eat
# 编写函数
def fun(obj): # obj是函数的形式参数，再定义处不知道这个形式参数的数据类型
    obj.eat()  # 通过变量obj(对象 )调用eat方法

# 创建三个对象
per=Person()
cat=Cat()
dog = Dog()

#调用fun函数
fun(per)  #pyhon中的多态，不关心对象的数据类型。只关心对象是否拥有同名方法
fun (cat)
fun(dog)
