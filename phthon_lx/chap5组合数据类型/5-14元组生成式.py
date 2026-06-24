t=(i for i in range(1,4))
print(t)  #解释是一个生成器对象
# t=tuple(t)  #转成元组
# print(t)

# for item in t: #遍历
#     print(item)

print(t.__next__())
print(t.__next__())
print(t.__next__())

t=tuple(t)
print(t)