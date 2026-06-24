#创建一个空列表，用于存储商品信息
lst=[]
for i in range(5): #循环5次
    goods=input('请输入商品的编号和商品的名称，每次只能输入一件商品：')
    lst.append(goods) #第一步：入库 把输入的商品附加到列表lst中

#第二步 使用for循环输出所有商品信息
for item in lst:
    print(item)

#创建一个空列表，用于存储购物车中的商品
cart=[]
while True:
    flag=False #代表没有商品的情况
    num=input('请输入购买的商品编号')
    #遍历商品列表，查询购买的商品是否存在，使用for循环遍历
    for item in lst:
        if num == item[0:4]:  #从商品中切出商品编号进行比较
            flag=True #代表商品已找到
            cart.append(item) #把选好的商品加入到购物车中
            print('商品已成功加入购物车')
            break #退出嵌套for循环
           #什么情况下商品不存在 flag=False
    if not flag and num!='q':
        print('商品不存在')
    if num == 'q':
        break #退出while循环
        break
print('*'*50)

#第四步 显示购物车中的商品
print('购物车中的商品为：')
cart.reverse()  #列表的反向操作
for item in cart:
    print(item)