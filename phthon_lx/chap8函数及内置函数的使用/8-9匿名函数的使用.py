def calc(a,b):
    return a+b
print(calc(6,4))


#匿名函数
print('-'*40)
s=lambda a,b: a+b  #s表示一个匿名函数
print(type(s))
#调用匿名函数
print(s(2,3))

print('-'*40)
lst=[10,20,30,40,50]
#列表的正常取值操作
for i in range(len(lst)):
    print(lst[i])
print()

print('-'*40)
#使用匿名函数进行列表取值
for i in range(len(lst)):
    result=lambda x:x[i]  #根据索引取值，result的类型是function,x是形式参数
    print(result(lst))         #lst是实际参数


#
student_scores=[
    {'name':'mm','score':90},
    {'name':'kk','score':80},
    {'name':'xx','score':98},
    {'name':'yy','score':69},
]
#对列表student_scores进行排序，排序的规则是字典里的成绩

student_scores.sort(key=lambda x:x['score'],reverse=True) #降序
print(student_scores)

