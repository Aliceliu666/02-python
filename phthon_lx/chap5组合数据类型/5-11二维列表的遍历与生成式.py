lst=[
    ['城市','环比','同比','定基'],
    ['上海',103,129,122],
    ['北京',103,126,123],
    ['广州',100,140,104]
]
print(lst)


#编列二维列表双层for循环
for row in lst:  #行
    for item in row:  #列
        print(item,end='\t')
    print()

#列表生成式生成一个4行5列的列表

lst2=[[j for j in range(5)]for i in range(4)]
print(lst2)