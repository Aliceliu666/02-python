#使用input()从键盘获取一个字符串，版普安字符串在列表中是否存在（函数体不能使用in），返回结果为true或者false
def get_find(s,lst):
    for item in lst:
        if s== item:
            return True
    return False
lst=['hello','world','beat']
s=input('请输入要判断的字符串')
result=get_find(s,lst)
print('存在' if result else  '不存在') #if...else的简写，三目运算 =  if result==True else result== False 利用到对象的布尔值
