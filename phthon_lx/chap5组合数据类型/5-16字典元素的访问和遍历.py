d={'hello':10,'world':20,'python':30}
#访问字典中的元素
#1.使用d[key]
print(d['hello'])  #根据键获取到对应值 10

#2.d.get(key)
print(d.get('hello'))

#这两种方法之间是有区别的，如果key不存在，d[key]这种方式会报错，d.get(key)可以制定默认值
#print(d['hi'])
print(d.get('hi'))
print(d.get('hi','不存在'))


#字典的遍历
for item in d.items():
    print(item)  #key=value组成一个元素

#使用for循环遍历时，分别获取键和值
for key,value in d.items():
    print(key,'---->',value)