#1、ZeroDivisionError  当除数为0时，引发的异常
#print(10/0)

#2.IndexError  索引超出范围引发的错误
# s=[1,2,3]
# print(s,type(s))
# print(s[3])

#3.KeyError   字典取值时候=key不存在
# dic={'name':'ysj','age':18}
# print(dic['hobby'])

#4.NameError  使用一个没有声明的变量引发的异常
#print(hello)

#5.SyntaxError  python中语法错误
#print('hello)

#6.
#print(int(a))

#7.AttributeError
# i=10
# print(i.name)


#8.TypeError  类型不合适
# print('s'+10)

#9.IndentationError 缩进不正确
s=[1,2,3,4,5,6,7,8,9]
x=0
for i in s:
    if i%2==0:
        x +=i
print(x)


