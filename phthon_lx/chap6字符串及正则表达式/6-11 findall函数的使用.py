import re #导入re模块
pattern='\d\.\d+'   #查找规则 \d:开头是0~9的数字  \.转义字符 \d:结尾是0~9+限定字符
s='I study Python 3.11 every day python3.8 I love you'
s2='3.8python I study every day '
s3='I study python every day'

lst=re.findall(pattern,s)
lst2=re.findall(pattern,s2)
lst3=re.findall(pattern,s3)
print(lst)
print(lst2)
print(lst3)