import random
lst=[item for item in range(1,11)]
print(lst)

lst=[item*item for item in range(1,11)]
print(lst)

lst=[random.randint(1,100) for _ in range(10)] #1~100之间的随机数
print(lst)

#从列表中选择符合条件的軅组成列表
lst=[ i for i in range(10) if i%2==0]
print(lst)