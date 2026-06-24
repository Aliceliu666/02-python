import re #导入re模块
pattern='\d\.\d+'   #查找规则 \d:开头是0~9的数字  \.转义字符 \d:结尾是0~9+限定字符
s='I study Python 3.11 every day'
match=re.match(pattern,s,re.IGNORECASE)
print(match)

s1='3.11 Python  I study every day'
match2=re.match(pattern,s1,re.IGNORECASE)
print(match2)

print('匹配值的其实位置:',match2.start())
print('匹配值的结束位置:',match2.end())
print('匹配区间的位置元素:',match2.span())
print('待匹配的字符串:',match2.string)
print('匹配的数据:',match2.group())