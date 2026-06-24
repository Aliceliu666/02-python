import time
now=time.time()  # 获取当前时间戳
print(now)

obj=time.localtime()  # struct_time对象
print(obj)

obj2=time.localtime(60)  # 60表示60秒
print(obj2)
print(type(obj2))
print('年份',obj2.tm_year)
print('月份',obj2.tm_mon)
print('日期',obj2.tm_mday)
print('时',obj2.tm_hour)
print('分',obj2.tm_min)
print('秒',obj2.tm_sec)
print('星期',obj2.tm_wday) # [0,6]的区间，4代表星期5
print('今年的第几天',obj2.tm_yday)
print(time.ctime())  # 时间戳对应的易读的字符串

# 时间日期格式化
print(time.strftime('%Y-%m-%d',time.localtime()))  # str-->字符串，f-->format,time-->时间
print(time.strftime('%H:%M:%S',time.localtime()))
print(time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(time.time())))

print('%B月份',time.strftime('%B',time.localtime()))
print('%A星期',time.strftime('%A',time.localtime()))


#  字符串转成struct_time
print(time.strptime('2015-12-12','%Y-%m-%d'))

time.sleep(30)
print('hello')
