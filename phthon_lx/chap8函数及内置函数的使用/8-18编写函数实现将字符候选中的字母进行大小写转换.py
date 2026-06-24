#要求:使用inpu()获取一个字符串，编写并传参，将字符串中的所有小写字母
def lower_upper(x):
    lst=[]
    for item in x:
        if 'A'<=item<='Z':
            lst.append(chr(ord(item) + 32)) #ord()将字母转换成Unicode码整数后加32，chr()整数转换成字符串
        elif 'a'<=item<='z':
            lst.append(chr(ord(item) - 32))
        else:
            lst.append(item)
    return ''.join(lst)  #拼接

#调用函数
s=input('请输入一个字符串：')
new_s=lower_upper(s)
print(new_s)