row=eval(input('请输入菱形的行数：'))
while row%2==0:  #判断行数的奇偶性，行数是偶数，则重新输入
    print('请再重新输入菱形的行数')
    row=eval(input('请输入菱形的行数：'))
    #输出菱形
top_row=(row+1)//2 #菱形上半部分的行数
 #输出菱形上半部分
for i in range(1,top_row+1):
    # 倒三角
    for j in range(1, top_row+1-i):
        print(' ', end='')
    for k in range(1, i*2):
        if k==1 or k==i*2-1:
            print('*', end='')
        else:
            print(' ', end='')
    print()
# 下半部分
bott_row=row//2
for i in range(1,bott_row+1):
    for j in range(1, i+1): # 直角三角形
        #print('&', end='')
        print(' ', end='')
    #print()
    #倒三角
    for k in range(1,2*bott_row-2*i+2):
        if k==1 or k==2*bott_row-2*i+2-1:
            print('*', end='')
        else:
            print(' ', end='')

    print()
