
def fac(n): #定义一个n的阶乘 N!=N*(N-1)
    if n==1:
        return 1
    else:
        return n*fac(n-1)

print(fac(5))  #5!=5*4*3*2*1

#print('5*4*3*3*1=',5*4*3*2*1)