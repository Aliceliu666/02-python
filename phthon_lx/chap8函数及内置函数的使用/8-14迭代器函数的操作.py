lst=[28,56,89,36,21]

#1.排序操作
asc_lst=sorted(lst) #默认升序
desc_lst=sorted(lst,reverse=True) #降序
print('原列表',lst)
print('升序',asc_lst)
print('降序',desc_lst)

#2.reversed反向
new_lst=reversed(lst) #<list_reverseiterator object at 0x01D2FD48>
print(new_lst)
print(list(new_lst))   #把new_lst转换成列表

#3.zip打包
x=['a','b','c']
y=['1','2','3']
zip_obj=zip(x,y) #<zip object at 0x012896E8>
print(zip_obj)
#print(list(zip_obj))

#4.enumerate 枚举
enum=enumerate(y,start=1)
print(type(enum))
print(list(enum))
print(tuple(enum))

#5.all
lst2=[10,20,40,'',60]
print(all(lst2))
print(all(lst))

#6.any
print(any(lst2))
print(any(lst))

#7.next()遍历
print(next(zip_obj))
print(next(zip_obj))
print(next(zip_obj))

#8 filter(function,iter)  参数是函数
def fun(num):
    return num%2==1 #可能是True，可能是False;基数的返回结果为True
obj=filter(fun,range(10))  #将range 0~9的数字取余（都执行一次fun函数操作）
print(list(obj))

#9.map
def upper(x):
    return x.upper()  #upper转换大小写
new_lst2=['hello','world']
obj2=map(upper,new_lst2)  #new_lst2里的元素全部执行一遍大写转换
print(list(obj2))

