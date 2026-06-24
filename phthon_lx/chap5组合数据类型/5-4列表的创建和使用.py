#直接用[]创建列表
list1=[1,2,'hello','world']
print(list1)
#用内置函数list()创建列表
list2=list('hello world')
print(list2)
list3=list(range(1,11,2))
print(list3)

#列表是序列的一种，对序列中使用的操作符、函数、运算符，列表均可以使用
print(list1+list2+list3) #列表相加
print(list1*3)           #列表相乘
print(len(list1))
print(max(list3))
print(min(list3))

print(list2.index('o'))
print(list2.count('l'))

#列表删除
list4=[10,20,30,40,50]
print(list4)
del list4

