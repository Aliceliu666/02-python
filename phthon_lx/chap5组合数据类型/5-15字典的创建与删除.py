#1.花括号创建字典
d={10:'cat',20:'dog',30:'duck',20:'zoo'}
print(d)  #key相同时候，新的value会进行覆盖

#2.zip()函数映射
lst1={10,20,30,40}
lst2={'cat','dog','duck','zoo'}
zipobj=zip(lst1,lst2)
print(zipobj)  #<zip object at 0x01239688>
#print(list(zipobj))   #[(40, 'duck'), (10, 'dog'), (20, 'cat'), (30, 'zoo')]

d=dict(zipobj)
print(d)  #{40: 'duck', 10: 'dog', 20: 'cat', 30: 'zoo'}

#3.使用参数创建
d=dict(cat=10,dog=20,zoo=30)  #左侧cat是键值，右侧是value
print(d)


t=(10,20,30,40)
print({t:100})  #t是key，100是值；元组可以作为字典中的key

# lst=[10,20,30,40]
# print({lst:100})  #TypeError: unhashable type: 'list'

#字典属于序列
print('max',max(d))
print('min',min(d))