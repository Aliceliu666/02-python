#eval(字符串)去掉字符串区执行里面的运算
s='3+3.14'
x=eval(s)   #使用eval函数去掉字符串的左右引号后执行加法运算
print(x,type(x))

#eval函数经常与input搭配使用，（input的结果是字符串类型）
age=eval(input('请输入你的年龄：')) #通过eval函数讲将输入字符串转成int，相当于执行了int()
print(age,type(age))

height=eval(input('请输入您的身高：'))
print(height,type(height))

hello='北京'
print(eval('hello'))  #去掉引号的hello代表一个变量，这个变量已经被赋值为北京
print(eval('北京'))    #去掉引号的北京没有被赋值为一个变量

