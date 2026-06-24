data=eval(input('请输入匹配的数据'))
match data:
    case {'name':lss,'age':20}: # python3.9不支持match语句
        print('字典')
    case [10,20,30]:
        print('列表')
    case (10,20,30):
        print('元组')
    case _:
        print('相当于多重if里的else')