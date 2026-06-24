#格式化输出商品的名称和单价
#需求：使用列表存储一些商品数据，使用循环遍历的输出商品信息，要求对商品信息的编号进行格式化为6位数，并在前面添加
#人民币符号的输出
lst=[
    ['01','电风扇','美的',500],
    ['02','洗衣机','TCL',1500],
    ['03','微波炉','老板',400],
]
print('编号\t\t名称\t\t品牌\t\t单价')
for item in lst:
    #print(item[0],item[1],item[2],item[3])
    for i in item:
        print(i,end='\t\t')
    print() #换行

#格式化
for item in lst:
    item[0]='0000'+item[0] # 商品信息的编号进行格式化为6位数
    item[3]='¥{0:.2f}'.format(item[3]) #前面添加人民币符号的输出并保留两位小数
print('编号\t\t\t名称\t\t\t品牌\t\t单价')
for item in lst:
    for i in item:
        print(i,end='\t\t')
    print() #换行