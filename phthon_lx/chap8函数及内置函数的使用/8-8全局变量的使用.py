c=100 #全局变量

def calc(a,b):
    return a+b+c
print(c)
print(calc(10,20))


def calc2(a,b):
    c=200  #局部变量的名称与全局变量相同
    return a+b+c    #当全局变量与局部变量的名称相同时，局部变量优先级高于全局变量
print(calc2(10,20))
print(c)

def calc3(a,b):
    global c    #s虽然是在函数中定义的变量，但是使用了global关键字声明，这个s变量变成了全局变量
    c=300        #声明和赋值必须分开写
    return a+b+c