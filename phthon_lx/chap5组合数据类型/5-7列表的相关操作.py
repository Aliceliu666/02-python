lst=['hello','world','python']
print('原列表',lst,id(lst))

#增加元素的操作
lst.append('sql')
print('增加元素后',lst,id(lst))

#使用insert(_index,x) 在指定的index位置插入元素x
lst.insert(1,'100')
print(lst)

#列表元素的删除
lst.remove('hello')
print('删除之后的列表',lst,id(lst))

#使用pop(index)根据索引取出元素
print(lst.pop(1))
print(lst)

#列表的反向输出
lst.reverse()
print(lst)

#列表的拷贝，会产生一个信封列表对象
new_lst=lst.copy()
print(lst,id(lst))
print(new_lst,id(new_lst))

#列表元素的修改
#（1）根据索引修改
lst[1]='harry'
print(lst)



#清除列表中所有的元素clear()
# lst.clear()
# print(lst,id(lst))