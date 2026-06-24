try:
    num1 = eval(input('请输入一个整数:'))
    num2 = eval(input('请输出入另一个整数:'))
    result = num1 / num2
    print('num1/num2=', result)
except ZeroDivisionError:
    print('除数为0')
except ValueError:
   print('不能将字符串转为整数')
except BaseException:
     print('未知异常')