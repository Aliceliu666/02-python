import re #导入re模块
pattern='\d\.\d+'   #查找规则 \d:开头是0~9的数字  \.转义字符 \d:结尾是0~9+限定字符
s='I study Python 3.11 every day python3.8 I love you'
match=re.search(pattern,s,re.IGNORECASE)
print(match)

s2='3.8python I study every day '
match2=re.search(pattern,s2,re.IGNORECASE)
print(match2)

s3=' I study python every day'
match3=re.search(pattern,s3,re.IGNORECASE)
print(match3)


#匹配字符串数据
print(match.group())
print(match2.group())