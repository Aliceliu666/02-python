a=10
b=20
print(dir(a) )  # python当中一切皆对象
print(a+b)  # 执行加法运算
print(a.__add__(b))
print(a.__sub__(b))  # 执行减法运算
print('-'*40)
print(a.__mul__(b))  # 执行乘法法运算
print(a.__truediv__(b))  # 执行除法法运算
print(a.__mod__(b))       # 取余
print(a.__floordiv__(b))  # 整除
print(a.__pow__(4))  # 幂运算
print(a.__lshift__(b))


print('-'*40)
print(f'{a}<{b}吗',a.__lt__(b))
print(f'{a}>={b}吗',a.__le__(b))
print(f'{a}=={b}吗',a.__eq__(b))
print('-'*40)
print(f'{a}>{b}吗',a.__gt__(b))
print(f'{a}<={b}吗',a.__ge__(b))
print(f'{a}!={b}吗',a.__ne__(b))