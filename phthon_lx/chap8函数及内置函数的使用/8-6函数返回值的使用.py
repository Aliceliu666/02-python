#函数的返回值
def calc(a,b):
    print(a+b)

#calc(20,30)
print(calc(2,3))


print('-'*30,'带返回值','-'*30)

def calc2(a,b):
    s=a+b
    return s   #将s返回给函数的调用处去处理

#print(calc2(1,2))

get_s=calc2(1,2)  #存储到变量中
print(get_s)

get_s2=calc2(calc2(1,2),3)  #1+2+3  先执行1+2，返回结果为3，再去执行calc2(3,3)
print(get_s2)


#返回值可以是多个
def get_sum(num):
    s=0        #累加和
    even_sum = 0  # 偶数和
    odd_sum=0  #奇数和
    for i in range(1,num+1):
        if i%2==0:  #说明是偶数
            even_sum+=i
        else:
            odd_sum+=i
        s=s+i
    return even_sum,odd_sum,s  #返回三个值

result=get_sum(10)
print(type(result))
print(result)

#系列解包赋值
a,b,c=get_sum(10)  #返回三个值，元组类型
print(a,b,c)


