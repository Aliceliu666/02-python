#直接用{}创建集合
s={10,20,30,40,50}
print(s,type(s))

#使用s()创建集合
s=set() #创建一个空集合
print(s,type(s))

s={}#创建的是集合还是字典
print(s,type(s))

s=set('helloworld')  #集合是无序的且不重复的
print(s,type(s))

s2= {10, 20, 30}
print(s2,type(s2))

s3=set(range(1,10))
print(s3,type(s3))

#集合属于序列的一种
print('max',max(s3))
print('min',min(s3))
print('sum',sum(s3))
print('len',len(s3))
print('avg',sum(s3)/len(s3))

print('9在集合中存在吗',9 in s3)
print('9在集合不存在吗',9 not in s3)

#集合的删除
del s3
print(s3)


