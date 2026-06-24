fruits=['apple','banana','orange']
counts=[1,2,3]
for f,c in zip(fruits,counts):
    match f,c:  # python3.9不支持match
        case 'apple',1:
            print('1个苹果')
        case 'banana',2:
            print('两根香蕉')
        case 'orange',3:
            print('三个橙子')