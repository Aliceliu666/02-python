# 需求：分析出租车和家用车的公共成员，提取出父类--汽车类
# 利用继承机制，实现出租车类和家用轿车类
# 最后，分别测试出租车类和家用轿车类对象的相关方法
class Car():
    def __init__(self,typ,no):
        self.typ=typ
        self.no=no

    def start(self):
        print('我是车，我能启动')

    def stop(self):
        print('我是车，我可以停止')

#
class TaxiCar(Car):
    def __init__(self,typ,no,company):
        super().__init__(typ,no)
        self.company=company
    # 重写父类的启动和停止
    def start(self):
        print('乘客你好！')
        print(f'我是{self.company}出租车公司，我的车牌是{self.no}，您要去哪里？')
    def stop(self):
        print('目的地到了，请注意您的物品！')
class FamilyCar(Car):
    def __init__(self,typ,no,name):
        super().__init__(typ,no) # 调用父类的初始化方法
        self.name=name  # 对实例属性进行赋值
    def start(self):
        print(f'我是{self.name}，我的轿车我做主')
    def stop(self):
        print('目的地到了，我们去玩吧！')

# 测试
taxi=TaxiCar('比亚迪','苏UBA200','长城')  # 创建TaxiCar的对象
taxi.start()
taxi.stop()
print('-'*60)
family=FamilyCar('奔驰','京A88888','张三')
family.start()
family.stop()
