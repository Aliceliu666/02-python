from lib2to3.pgen2.tokenize import printtoken

s=0 #存储累加和
i=1 #初始化变量
while i<11:
    s+=i #语句块
    if s>20:
        print('累加和大于20的当前数字：', i)
        break
    i+=1 #改变变量 不改变变量的话会出现死循环
print('-------------------------')

i=0
while i<3:
    user_name=input('请输入账号：')
    pwd=input('请输入密码：')
    if user_name=='lss' and pwd=='888888':
        print('系统正在登录！')
        break
    else:
        if i<2:
            print('用户密码输入不正确，你还有',2-i,'次机会')
    i+=1 #改变变量
else:
    print('您已连续三次输入错误，请稍后再试')




