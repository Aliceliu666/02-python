# 三行四列
for i in range(1, 4):  #外层循环行
    for j in range(1, 5):  #内层循环列
        print('*', end='')
    print()  #空的print语句，目的是换行

print('-------直角三角形--------')
for i in range(1, 6):  # 5行
    for j in range(1, i + 1):  # *的个数与行数相同range(1,2)
        print('*', end='')
    print()

print('-------倒直角三角形--------')
for i in range(1, 6): # 三角形行数，5行
    for j in range(1, 7-i): # 5、4、3、2、1
        print('*', end='')
    print()

print('-------等腰三角形--------')
"""
&&&&*
&&&***
&&*****
&*******
*********
"""
for i in range(1, 6): # 5行-->1、3、5、7、9 #-->(1,2)/(1,4)/(1,6)/(1,8)/(1,10)
    for j in range(1, 6-i):
        print(' ', end='')  #print('&', end='')
    for j in range(1, i*2):
        print('*', end='')
    print()


