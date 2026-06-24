lst=[
    {'rating':[9.7,50],'id':'1292025','type':['犯罪','剧情'],'title':'肖生克的救赎','actors':['蒂姆.罗宾斯','摩根。弗里曼']},
{'rating':[9.6,50],'id':'1291546','type':['爱情','剧情','同性'],'title':'霸王别姬','actors':['张国荣','张丰毅','巩俐']},
{'rating':[9.6,50],'id':'1291541','type':['犯罪','剧情','嫌疑'],'title':'控方证人','actors':['泰隆.鲍华','玛丽.戴德利']}
]
name=input('请输入查询的演员:')
for item in lst:
   # print(item) #输出字典
    # for movie in item:
    #     actor=item['actors']
    #     if name in actor:
    #         print(name,'出演了',movie)
    actors_lst=item.get('actors') #从lst列表中获取演员列表
    #print(actors_lst)
    if name in actors_lst:
        title=item['title']
        print(title)
        print(name,'出演了',title)