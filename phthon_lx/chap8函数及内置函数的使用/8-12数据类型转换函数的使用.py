print('非空字符串的布尔值',bool('hello'))
print('非空字符串的布尔值',bool(''))
print('空列表的布尔值',bool([]))
print('空列表的布尔值',bool(list()))
print('空元组的布尔值',bool(()))
print('空元组的布尔值',bool(tuple()))
print('空集合的布尔值',bool(set()))
print('空字典的布尔值',bool({}))
print('空字典的布尔值',bool(dict()))
print('-'*50)
print('非0数值的布尔值',bool(12))
print('0数值的布尔值',bool(0))
print('0.1数值的布尔值',bool(0.0))
print('-'*50)
#将其他类型转换成字符串
lst=[1,2,3,4,5,6,7,8,9]
print(type(lst),lst)
s=str(lst)
print(type(s),s)
print('-'*50,'float类型和str类型转成int类型','-'*50)
#float类型和str类型转成int类型
print(int(90.1)+int('10'))

print('-'*50,'int类型和str类型转成float类型','-'*50)
print(float(90.1)+float('1.9'))

print('-'*50,'str类型转成列表类型','-'*50)
s='hello'
print(list(s))
print('-'*50,'序列转换类型','-'*50)
seq=range(1,10)
print(list(seq))
print(tuple(seq),)
print(set(seq),type(set(seq)))
print(list(seq))





