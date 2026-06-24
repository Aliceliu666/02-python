#sorted会产生新的列表对象

lst=[10,31,5,10,45,134,34]
print('原列表',lst)

asc_lst=sorted(lst)  #默认升序
print('升序',asc_lst)

desc_lst=sorted(lst,reverse=True)
print('降序',desc_lst)



lst2=['cat','Dog','apple','Pear','Plant']
print('原列表',lst2)

new_lst2=sorted(lst2,key=str.lower)
print('原列表',lst2)
print('排序后的列表',new_lst2)

desc_lst2=sorted(lst2,reverse=True)
print('lst2降序',desc_lst2)