s=0
for i in range(1,101):
    if i%2==1:
     #   i+=1
        continue
    s+=i #偶数累加和
    #i+=1
print('1-100偶数的累加和',s)
