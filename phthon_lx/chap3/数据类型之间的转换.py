x=10
y=3
z=x/3  #隐式转换，通过运算转换了计算结果的数据类型
print('z的数据类型：',type(z))

#flaot转int
print('float转换为int',int(z))
print('float转换位int',int(-3.19))

#int转float
print('int转为float',float(3))

#chr()ord()一对
print(ord('杨'))  #杨在unicode中对的数值
print(chr(26472)) #26472在unicode里对应的字符是杨

#进制之间的转换，十进制与其他进制之间的转换
print('十进制转十六进制：',hex(26472))
print('十进制转八进制：',oct(26472))
print('十进制转二进制：',bin(26472))

#总结，转换之后的结果数据类型是字符串