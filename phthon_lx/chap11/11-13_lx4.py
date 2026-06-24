# 模拟淘宝客服自动回复
# 需求：淘宝客服为了快速回复买家问题，设置了自动回复的功能，当有人咨询的时，客服自助系统会首先使用提前规划好的内容进行回复，
# 用python程序实现这个功能
def find_answer(question):
    with open('replay.txt','r',encoding='utf-8') as file:
        while True:
            line=file.readline() # 第一次循环 ，读订单后的内容：订单|如果您有任何订单问题，可以登录淘宝账号，点击"我的订单"，查看订单详情
            if line=='':
                break # 退出while循环
                #字符串的拆分操作
            keyword=line.split('|')[0]
            reply=line.split('|')[1]
            #
            if keyword in question:
                return reply
    return False

if __name__=='__main__':
    question=input('hi，xxx你好，小米在此等您很久了，有什么烦恼和小米说说吧：')
    while True:
        if question=='bye':
            break # 退出循环
        else:
            # 开始查找要回复的答案
            reply=find_answer(question)
            if reply==False: # 函数的返回值如果是False
                question=input('小米不知道你在说什么，您可以问我一些关于订单、物流、支付、账户方面的问题，退出请输入bye：')
            else:
                print(reply)
                question=input('小猪，您还可以问一些关于订单、物流、支付、账户方面的问题，退出请输入bye：')
    print('小猪，再见！')


