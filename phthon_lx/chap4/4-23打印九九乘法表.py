for i in range(1,10):
    for j in range(1,1+i):
        print(str(j)+'*'+str(i)+'='+str(j*i),end='\t')
    print()