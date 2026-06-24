number1=eval(input('请输入你的彩票号码：'))

if number1==98756:
    print('恭喜您中奖了！')

if number1!=98756:
    print('很遗憾本次没有中奖！')

print('--------以上if判断的表达式是通过比较运算计算出来的,结算的结果是布尔类型--------')
n=98
if n%2:  #98%2的余数是0，0的布尔数是false，非0的布尔数是True
    print(n,'n为奇数')   #由于98%2等于0是false，所以改行代码不执行

if not n%2: #not false是结果是True
    print(n,'n为偶数')

print('---------判断一个字符串是空字符串---------')
x=input('输入一个字符串：')

if x: #再python中一切皆对象，每个对象都有一个布尔值，非空字符串的布尔值是True，空字符串的布尔值是False
    print('x是一个非空字符串.')

if not x:  #空字符串的布尔值是False，取反的话 not false就是True
    print('x是一个空字符串！')

print('---------表达式可以是一个单纯的布尔类型的值---------')
flag=eval(input('请输入一个布尔类型的值：Ture或False'))
if flag:
    print('flag=True')
if not flag:
    print('flag=False')

print('---------使用if语句时，如果语句中只有一句代码，那么可以将语句块直接写在冒号后面---------')
a=10
b=2
if a>b:max=a
print('a和b的最大值是：',max)