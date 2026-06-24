x=20
y=10
x=x+y  #将x+y的值赋予给x，x=30
print(x)

x+=y  # 相当于x=x+y
print(x)
x-=y   # 相当于x=x-y
print(x)
x*=y  #相当于x=x*y
print(x)
x/=y  #相当于x=x/y #发生了隐形数据类型转换
print(x)
print(type(x))
x%=y  # x=x%y
print(x)

z=3
y//=z # y=y//z
print(z)
y**=z  #y=y**z
print(y)

#python支持键式赋值
a=b=c=100
print(a,b,c)

#python支持系列解包赋值
a,b=10,20 # a=10 b=20
print(a,b,)

print('------如何交换两个变量的值-------')
a,b=b,a
print(a,b)

