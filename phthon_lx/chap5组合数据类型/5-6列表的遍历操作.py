lst=[10,20,30,40,50]
#使用for循环遍历
for i in lst:
    print(i)

#使用for循环，range(),len(),根据索引遍历
for i in range(0,len(lst)):
    print(i,'-->',lst[i])


#使用enum()遍历
for index,item in enumerate(lst):
    print(index,item)  #index是序号，不是索引值

#手动修改起始值
for index,item in enumerate(lst,start=1):
    print(index,item)  #index是序号，不是索引值