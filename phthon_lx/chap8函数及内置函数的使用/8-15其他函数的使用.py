#format()
print(format(3.14,'20')) #数值默认右对齐
print(format(3.14,'.2f'))

print(format('hello','20')) #字符串默认左对齐
print(format('hello','*<20')) #*表示填充符(可以用其他符号代替)，<表示左对齐，20表示的是显示的宽度
print(format('hello','*>20')) #*表示填充符(可以用其他符号代替)，>表示右对齐，20表示的是显示的宽度
print(format('hello','*^20')) #*表示填充符(可以用其他符号代替)，^表示居中对齐，20表示的是显示的宽度


print(format(3.1415926,'.2f'))  #取两位小数
print(format(20,'b')) #二进制
print(format(20,'o')) #八进制
print(format(20,'x')) #十六进制
print(format(20,'X')) #十六进制

print('-'*50)
print(len('hello'))
print(len([10,20,30]))

print('-'*50)
print(id(10))
print(id(200))
print(id('hello'))
print(id('hello'))

print('-'*50)
print(type('hello'))
print(type(10))

print('-'*50)
print(eval('10*50')) #eval数据转换‘10*50’由字符串转化为数值
print(eval('10>100'))
print(eval('10<100'))

