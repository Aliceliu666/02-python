print(True and True)
print(True and False)
print(False and False)
print(False and True)
print('-'*40)

print(8>7 and 6<8)
print(8>7 and 6<5)
print(8>9 and 6>5)
print(8>9 and 6>58)
print(8<7 and 10/0)  #False 10/0没有运算，当第一个表发式的结果为false，直接得结果，不会再计算and右侧的表达式
print('-'*40)

print(True or True)
print(True or False)
print(False or True)
print(False or False)

print('-'*40)
print(8>7 or 10/0) #True or的左侧表达式为True时候根本不执行or右侧的表达式

print('-'*40)
print( not True) #取反
print( not False) #True
print(not (8>7)) #False


