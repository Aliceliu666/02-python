# 需求：创建xx客服管理系统的额登陆界面，每次登录时，将用户的登录日志写入文件中，并可以在程序中查看用户的登录日志
import time

from Demos.win32ts_logoff_disconnected import username


def show_info():
    print('输入提示数字，执行相应的操作：0.退出 1.查看登录日志')

# 记录日志
def write_loginfo(username):
    with open('log.txt','a',encoding='utf-8') as file:
        s=f'用户名{username},登录时间:{time.strftime("%y-%m-%d %H:%M:%S",time.localtime(time.time()))}'
        file.write(s)
        file.write('\n')

# 读取日志记录
def read_loginfo():
    with open('log.txt','r',encoding='utf-8') as file:
        while True:
            line=file.readline()
            if line=='':
                break
            else:
                print(line)

if __name__=='__main__':
    #write_loginfo('admin')
    username=input('请输入用户名：')
    pwd=input('请输入密码')
    if username=='admin' and pwd=='admin':
        print('登录成功')
        # 将登录信息写进日志文件
        write_loginfo(username)
        # 提示用户操作
        show_info()
        num=eval(input('请输入操作的数字'))
        while True:
            if num==0:
                print('退出成功')
                break
            elif num==1:
                print('查看登录日志')
                read_loginfo()
                show_info() # 再调用一次显示信息，就会出现提示信息
            else:
                print('对不起，您输入的信息有误')
                show_info()
            num=eval(input('请输入操作的数字'))

    else:
        print('用户名或密码不正确')



