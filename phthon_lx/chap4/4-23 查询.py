from random import choice

answer='y' #(1)初始化变量
while answer=='y': #(2)判断条件
    #循环语句快
    print('-------------------欢迎使用10086查询功能--------------------------')
    print('1.查询当前余额')
    print('2.查询当前剩余流量')
    print('3.查询套餐月租')
    print('0.退出系统')
    choice=input('请输入你要执行的查询项')
    if choice=='1':
        print('当前余额是30元')
    elif choice=='2':
        print('当前剩余流量是10G')
    elif choice=='3':
        print('当前月租是110')
    elif choice=='0':
        print('退出查询，谢谢使用')
        break
    else:
        print('您输入有误，请重新输入')
    answer=input('还需要重新查询吗y/n') #(4)改变变量
else: #while...else
    print('退出查询，谢谢使用')
