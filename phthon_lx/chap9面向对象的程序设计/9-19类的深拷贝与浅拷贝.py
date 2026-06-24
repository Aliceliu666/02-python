class CPU:
    pass
class Disk:
    pass
class Computer:
    # 计算机由CPU和硬盘组成
    def __init__(self,cpu,disk):
        self.cpu = cpu
        self.disk = disk






# 创建对象
cpu=CPU()   # 创建一个CPU对象
disk=Disk() # 创建一个硬盘对象

com=Computer(cpu,disk) # 创建一个计算机对象

# 变量（对象）的赋值
com1=com
print(com,'com子对象的内存地址：',com.cpu,com.disk)  # 内存地址：<__main__.Computer object at 0x0165FE50>
print(com1,'com1子对象的内存地址：',com1.cpu,com1.disk) # 内存地址：<__main__.Computer object at 0x0165FE50>
print('--------com与com1指向的是同一个对象-------')

# 类对象的浅拷贝
print('-------浅拷贝-------')
import copy  # 导入copy模块
com2=copy.copy(com) # com2是新产生的对象，com2的子对象是cpu、disk
print(com,'com子对象的内存地址：',com.cpu,com.disk)
print(com2,'com2子对象的内存地址：',com2.cpu,com2.disk)

# 类对象的深拷贝
print('-------深拷贝-------')
import copy  # 导入copy模块
com3=copy.deepcopy(com) # com3是新产生的对象，com2的子对象cpu、disk重新产生
print(com,'com子对象的内存地址：',com.cpu,com.disk)
print(com3,'com3子对象的内存地址：',com3.cpu,com3.disk)
