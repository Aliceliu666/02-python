#统计字符串中出现指定字符的次数
#需求：声明一个字符串"HelloPython,HelloJava,cellophane",用户从键盘录入要查询的字符(不区分大小写)，
#要求统计处要查找的字符在字符串中出现的次数

s='HelloPython,HelloJava,hellophp'
word=input('请输入你要统计的字符:')
print(s.upper().count(word)) # s.upper把字符串s中的字符全部转成大写

print('{0}在{1}一共出现{2}'.format(word,s,s.upper().count(word)))