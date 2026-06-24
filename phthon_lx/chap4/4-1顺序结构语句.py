#赋值运算符的顺序 是从左到右的
name='lily'
age=18
e=f=g=h=10 #链式赋值方式
a,b,c,d='room' #字符串分解赋值
print(a)
print(b)
print(c)
print(d)

print('--------输入/输出语句是典型的顺序结构语句--------')
name1=input('请输入你的名字：')
age1=eval(input('请输入你的年龄：'))
luck_number=eval(input('请输入你的幸运数字：'))
print('姓名：',name1)
print('年龄',age1)
print('幸运数字：',luck_number)
