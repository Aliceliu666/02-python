number=eval(input('请输入六位数中奖号码：'))
print(number)

#if...else

if number==98658:
    print('恭喜你中奖了！')
else:
    print('你未中本期大奖！')


print('------以上代码可以用条件表达式进行简化------')
result='恭喜中奖了！' if number==98658 else '未中奖！'
print(result)


