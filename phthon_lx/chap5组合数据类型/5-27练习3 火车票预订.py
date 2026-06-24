# 创建一个字典来存储车票信息，使用车次作为key，使用其他信息作为value
dict_ticket={
    'G1569':['北京南-天津南','18:06','18:39','00:33'],
    'G1548':['北京南-天津南','18:15','18:49','00:34'],
    'G8917':['北京南-天津西','18:20','18:59','00:39'],
    'G5680':['北京南-天津南','18:35','19:09','00:34']
}
print('车次         出发站-到达站     出发时间    到达时间     历时时长')
#遍历字典中的元素
for key in dict_ticket.keys():
    print(key,end='\t\t') #未换行原因，因为车次和车次的信息在一行显示
    #根据key获取出来的值是一个列表
    #for value in dict_ticket[key]:
    for item in dict_ticket.get(key):
        print(item,end='\t\t')

    #换行
    print()

#输入购买车次
train_no=input('请输入购买的车次：')
#根据key获取值
info=dict_ticket.get(train_no,'车次不存在')  #info是列表类型
#判断车次是否存在
if info!='车次不存在':
    person=input('请输入乘车人，如果多位乘车人请用逗号隔开：')
    s=info[0]+''+info[1]+'开，'
    print('您购买了'+train_no+''+s+'请'+person+'携带有效证件进行检票。【铁路客服】')
else:
    print('对不起，选择的车次可能不存在')