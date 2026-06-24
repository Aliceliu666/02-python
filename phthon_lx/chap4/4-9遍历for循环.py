#for...in...
#遍历字符串
for i in 'hello':
    print(i)

for i in range(1,11):
    #print(i)
    if i % 2 == 0:
        print(i,'是偶数')

#计算1-10的累加和
s=0
for i in range(1,11):
    s+=i #s=s+i
print('1~10的累加和',s)

print('-------100-999之间的水仙花数量---------')
'''
e.g. 153=3*3*3+5*5*5+1*1*1
'''
for i in range(100,1000):
    sd= i%10             #获取个位上的数
    tens= i//10%10       #获取十位上的数
    hundreds= i//100     #获取百位上的数
    #判断
    if sd**3+tens**3+hundreds**3==i:
        print(i)