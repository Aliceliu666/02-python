try:
    num1 = eval(input('请输入一个整数:'))
    num2 = eval(input('请输出入另一个整数:'))
    result = num1 / num2

except NameError:
    print('除数为0')
except ValueError:
    print('不能将字符串转为整数')
except BaseException:
   print('未知异常')
else:
    print('num1/num2=', result)
finally:
    print('程序执行结束!')
