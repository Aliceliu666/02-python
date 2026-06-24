import random
d={item :random.randint(1,100) for item in range(4)}
print(d)

#创建两个列表，映射
lst=[101,102,103]
lst2=['lily','apple','pear']
d= {key:value for key,value in zip(lst,lst2)}
print(d)