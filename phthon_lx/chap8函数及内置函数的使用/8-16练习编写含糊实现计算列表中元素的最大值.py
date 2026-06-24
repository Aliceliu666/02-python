#随机产生10个元素，存储到列表中，编写函数获取这个列表中元素的最大值（不可以使用max()）
import random  #产生随机数
def get_max(lst):
    x = lst[0] #存储元素的最大值
    #遍历
    for i in range(1,len(lst)):
        if lst[i]>x:
            x = lst[i] #对最大值x重新赋值

        return x

#调用函数
lst=[ random.randint(1,100) for item in range(10)]
print(lst)

#计算lst列表元素的最大值
print(get_max(lst))

