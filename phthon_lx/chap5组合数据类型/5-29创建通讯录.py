#创建一个空集合
s=set()

#录入5位好友的姓名和电话号码
for i in range(1,6):
    info=input(f'请输入第{i}位好友的姓名和手机号：')
    #把输入的姓名和手机号添加到集合
    s.add(info)
for item in s:
    print(item)