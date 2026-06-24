lst=[10,31,5,10,45,134,34]
print('原列表输出',lst)

#sort排序，默认升序
lst.sort()
print('升序：',lst)

#sort排序，降序
lst.sort(reverse=True)
print('降序',lst)


print('----------------------------------')
lst2=['cat','Dog','dolby','Pear','Plant']
print('原列表',lst2)

#升序
lst2.sort()
print('升序',lst2)

#降序
lst2.sort(reverse=True)
print('降序',lst2)

#忽略大小写进行排序
lst2.sort(key=str.lower)
print(lst2)