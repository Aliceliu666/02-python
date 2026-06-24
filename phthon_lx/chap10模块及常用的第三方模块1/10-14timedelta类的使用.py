from datetime import  datetime
from datetime import timedelta

# 创建两个datetime类的对象
delta1=datetime(2028,10,1)-datetime(2028,5,1)
print('delta1的数据类型是：',type(delta1),'delta1表示的数据是：',delta1)

print('2028年5月1日之后的153天是：',datetime(2028,5,1)+delta1)

# 通过传入参数的方式创建一个timedelta对象
dt1=timedelta(10)
print('dt1的数据类型是：',type(dt1),'dt1表示的数据是：',dt1)

dt2=timedelta(10,1,2,3,)
print('dt2的数据类型是：',type(dt2),'dt1表示的数据是：',dt2)