luck_number=3

my_name='lili'

print('my_name的数据类型是：',type(my_name))


#python 动态修改数据类型，通过给变量赋不同值可以直接修改

my_name=3
print('my_name的数据类型是：',type(my_name))


#python中允许多个变量指向同一个值
no=number=1024
print(no,number)
print(id(no),id(number))  #id()查看对象的内存地址