import re
pattern = '黑客|破解|反爬'
s='我想学习python去破解一些vip视屏，python可以实现无底线爬虫吗'
new_s=re.sub(pattern,'xxx',s)
print(new_s)

s2='https://www.bilibili.com/video/BV1wD4y1o7AS?spm_id_from=333.788.player.switch&vd_source=afed8ef1af929c95b89738564561d940&p=74'
pattern2='[?|q]'
lst=re.split(pattern2,s2)
print(lst)