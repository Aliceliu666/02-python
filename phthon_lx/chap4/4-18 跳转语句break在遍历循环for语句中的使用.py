for i in 'world':
    if i=='o':
        break
    print(i)

print('---------------------------')
i=0
for i in range(3):
    user_name=input('请输入用登录用户：')
    psw=input('请输入登录密码：')
    if user_name=='lss' and psw=='88888888':
        print('登录成功')
        break
    else:
        if i < 2:
            print('用户名或密码输入不正确，你还有',2-i,'次机会')
        #i += 1
else:
    print('三次均输入错误')

