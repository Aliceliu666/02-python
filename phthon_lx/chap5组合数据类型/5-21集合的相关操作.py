s={10,29,30,56}

s.add(39) #向集合中添加元素
print(s)
s.remove(10) #向集合中删除元素
print(s)
# s.clear()
# print(s)

#集合的遍历
for item in s:
    print(item)

for index,item in enumerate(s):
    print(index,'---->',item)

for index,item in enumerate(s,start=1):
    print(index,'---->',item)

#集合生成式
s={i for i in range(1,10)}
print(s)

s={i for i in range(1,10) if i%2==1}
print(s)