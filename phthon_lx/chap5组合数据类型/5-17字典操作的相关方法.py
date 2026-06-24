d={1001:'王华',1002:'李雷',1003:'张前'}
print(d)

#向字典中增加元素
d[1004]='韩梅' #直接使用赋值运算可以向字典中增加元素
print(d)

#获取字典中的key
keys=d.keys()
print(keys)  #dict_keys([1001, 1002, 1003, 1004])
print(list(keys)) #通过列表转换获取每一个key
print(tuple(keys)) #通过元组转换获取每一个key

#获取字典中的value
values=d.values()
print(values)  #dict_values(['王华', '李雷', '张前', '韩梅'])

#将字典中的数据转换成key-value的形式，使用元组的方式进行展现
lst=list(d.items())
print(lst)
print(list(d.items()))

print(dict(d.items()))

#使用pop函数提取删除元素
print(d.pop(1001))
print(d)

print(d.pop(1009,'不存在')) #提取删除不存在的值

#使用popitem函数随机提取删除元素
print(d.popitem())
print(d)

#清空字典的所有元素
d.clear()
print(d)

#python当中一切皆对象，每个对象都有一个布尔值
print(bool(d))   #空字典的布尔值为False
