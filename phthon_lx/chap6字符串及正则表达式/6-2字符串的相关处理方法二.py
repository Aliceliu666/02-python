s='HelloWorld'

#字符串的替换
new_s1=s.replace('o','奥',1) #最后一个参数是替换次数，默认是全部替换
print(new_s1)

#字符串在指定的宽度范围内居中
print(s.center(20))
print(s.center(50,'*'))

#去掉字符串左右的空格strip
s1='    hello world    '
print(s1)
print(s1.strip())
print(s1.lstrip()) #只去掉左侧的空格
print(s1.rstrip()) #只去掉右侧的空格

#去掉字符串中指定的字符
s2='dl-helloworld'
print(s2.strip('ld')) #与顺序无关
print(s2.lstrip('ld'))  #去掉左边的
print(s2.rstrip('dl'))  #去掉右边的

