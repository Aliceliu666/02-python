# 1.import 模块名
import my_info
print(my_info.name)
my_info.info()


import my_info as a
print(a.name)
a.info()

# 2.from...import name
from my_info import name  # 导入一个具体的变量名称
print(name)

from my_info import info # 导入一个具体的函数名称
info()


from my_info import *  #导入通配符
print(name)
info()

# 同时导入多个模块用逗号分隔
import math,time,random