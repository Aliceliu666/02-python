#定义可变位置参数
def fun(*para):
    print(type(para))
    for item in para:
        print(item)

#调用
fun(1,2,3)
fun('alice','bob')
fun('alice','bob',[1,2,3])

#在调用时，参数前面加一颗星，会将列表进行解包
fun('alice','bob',*[1,2,3])



#定义个数可变关键字参数
def fun2(**kwpara):
    print(type(kwpara))
    for key,value in kwpara.items():
        print(key,'---->',value)


#调用
fun2(name='alice',age=20)
fun2(name='alice',age=20,height=160)