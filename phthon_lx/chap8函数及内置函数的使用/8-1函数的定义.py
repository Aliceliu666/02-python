def get_sum(num):
    s= 0
    for i in range(1,num+1):  #num函数定义的参数是 形式参数
        s += i
    print(f'1到{num}之间的累加和为：{s}')


#函数调用
get_sum(10)  #传入值是10，10是实际参数  函数调用的参数是实际参数
get_sum(100)
get_sum(1000)