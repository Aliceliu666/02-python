t=('a','b','c','d','e','f')
print(t)
print(t,type(t))

#元组支持切片
t1=t[0:5:2]
print(t1)

for item in t:
    print(item)

#for+range()+len())
for i in range(len(t)):
    print(t[i])

#使用内置函数enumerate()
for index,item in enumerate(t):
    print(index,'---->',item)


for index,item in enumerate(t,start=1): #修改开始序号
    print(index,'---->',item)
    print(index,'---->',item)