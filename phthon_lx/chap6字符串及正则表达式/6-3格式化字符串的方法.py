#1)占位符的使用
name='lss'
age=18
score=98.5
print('name:%s,age:%d,score:%f' % (name,age,score))
print('name:%s,age:%d,score:%.1f' % (name,age,score)) #成绩保留的小数点位数


#2)f-string ,使用{}
print(f'name:{name},age:{age},score:{score}')

#3)使用字符串的format方法
print('name:{0},age:{1},score:{2}'.format(name,age,score))
print('name:{1},age:{2},score:{0}'.format(score,name,age)) #索引对应的是format里的索引位置

