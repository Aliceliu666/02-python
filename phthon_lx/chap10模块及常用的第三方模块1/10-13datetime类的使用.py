from datetime import datetime # 从datetime模块中导入datetime类
dt=datetime.now()
print('当前系统时间为：',dt)
print(dt.year)
print(dt.month)


# datetime是一个类，手动创建这个类的对象
dt2=datetime(2025,12,12,15,35,30)
print('dt2的数据类型是',type(dt2),'dt2表示的日期时间是：',dt2)
print('年:',dt2.year,'月:',dt2.month,'日:',dt2.day)
print('时：',dt2.hour,'分:',dt2.minute,'秒:',dt2.second)


# 比较两个datetime类对象的大小
labor_day=datetime(2030,5,1,15,35,30)

national_day=datetime(2030,10,1,15,35,30)
print('2030年的5月1日比2030年的10月1日早吗',labor_day<national_day)


# datetime类型可与字符串进行转换

now_dt=datetime.now()
now_dt_str=now_dt.strftime('%Y/%m/%d %H:%M:%S')
print(type(now_dt),now_dt)
print(type(now_dt_str),now_dt_str)

# 字符串类型转换成datetime类型
dt_str='2025年12月12日 15时52分'
dt3=datetime.strptime(dt_str,'%Y年%m月%d日 %H时%M分')
print('dt_str的数据类型是：',type(dt_str),'dt_str所表示的数据是：',dt_str)
print('dt3的数据类型是：',type(dt3),'dt3所表示的数据是：',dt3)
