import random
rand=random.randint(1,100) #产生随机数字
count=1 #记录猜数的次数
while count<=10:
    number=eval(input('1-100的随机数，你来猜：'))
    if number==rand:
        print('恭喜你，才对了')
        break
    elif number>rand:
        print('猜大了')
    elif number<rand:
        print('猜小了')

    count+=1  #count累加
#判断次数
if count<=3:
    print('真聪明，一共猜了',count,'次')
elif count<=5:
    print('还可以，一共猜了',count,'次')
else:
    print('猜的次数有点多，一共猜了',count,'次')