lst=[88,86,89,00,99] #两位数的员工出生年份
print(lst)

#出生年份由两位数变成四位数
#方式1：遍历
# for index in range(len(lst)):
#     if str(lst[index])!='0':
#         lst[index]='19'+str(lst[index])  #拼接年份，再赋值
#     else:
#         lst[index]='200'+str(lst[index])
#
# print('修改后的员工年份',lst)

#方式2：使用enumerate()函数
for index,value in enumerate(lst):
    if str(value) != '0':
        lst[index]='19'+str(value)  #拼接年份，再赋值
    else:
        lst[index]='200'+str(value)

print('修改后的员工年份',lst)


