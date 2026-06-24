import random  #导入魔模块

# 设置随机数的种子
random.seed(10)
print(random.random())  # [0,1.0)
print(random.random())

print('-'*60)
random.seed(10)
print(random.randint(1,100))  #随机数范围[1,100]


print('-'*60)
for i in range(10):
    print(random.randrange(1,10,3))  # [m,n)步长为k，m-->start-->1,n-->stop-->10,k-->step-->3

print('-'*60)
print(random.uniform(1,100))  # 生成随机小鼠范围[1,100]

print('-'*60)
lst=[i for i in range(1,11)]
print(random.choice(lst))  # lst是列表也被称为序列  choice从序列中随机选择一个元素

print('-'*60)
#随机排序
random.shuffle(lst)
print(lst)

random.shuffle(lst)
print(lst)

print('-'*60)
print(random.sample(range(1,10),3))