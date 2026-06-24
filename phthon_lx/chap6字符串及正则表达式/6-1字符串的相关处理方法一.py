#字符串大小写转换
s1='helloworld'
print(s1,type(s1))
new_s2=s1.lower()  #s1.lower转成小写字母
print(new_s2)

new_s3=s1.upper() #s1.upper转成大写写字母
print(new_s3)

#字符串的分割
e_mail='lss@qq.com'
print(e_mail,)
lst=e_mail.split('@')
print(lst,type(lst))
print('邮箱名是：',lst[0],'域名是：',lst[1])

#统计子字符串输出次数
print(s1.count('o'))

#检索操作
print(s1.find('o')) #查询o在字符串中首次出现的位置
print(s1.index('o'))

print(s1.find('i'))  #-1是没有找到
#print(s1.index('i')) #ValueError: substring not found

#判断前缀和后缀
print(s1.startswith('h'))  #True
print(s1.startswith('l'))  #False

print('demo.py'.endswith('.py'))  #True
print('text.txt'.endswith('.txt')) #True

