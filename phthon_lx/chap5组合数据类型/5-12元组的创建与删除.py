#使用小括号创建
from itertools import count

t=('hello',[10,20,30],'world','python')
print(t)

#使用tuple()
t1=tuple('hello world')
print(t1)

t2=tuple(['hello','world'])
print(t2)

t3=tuple([1,2,3,4,8,1])

print('1在t3中是否存在',1 in t3)
print('6在t3中是否存在',6 not in t3)
print('6在t3中是否存在',6 in t3)
print('1在t3中是否存在',1 not in t3)
print('t3中的最大值是：',max(t3))
print('t3中的最小值是：',min(t3))
print('计算t3中元素的个数',len(t3))
print('计算t3中1的个数',t3.count(1))
print('index',t3.index(1))


#元组中只有一个元素
t4=(10)
print(t4,type(t4))  #int类型不是元组

#元组中只有一个元素的时候， 逗号不可以省 ，int类型不是元组
t5=(10,)
print(t5,type(t5))

#删除元组
#del t5
print(t5) 