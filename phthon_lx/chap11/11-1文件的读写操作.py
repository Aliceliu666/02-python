# chap11文件及IO操作
# 定义一个写入的函数
def my_write():
    # 1.（打开）创建打开文件
    file=open('a.txt','w',encoding='utf-8')
    # 2.操作文件
    file.write('好好学习，天天向上')
    # 3.关闭
    file.close()
# 定义一个读出函数
def my_read():
    # 1.（打开）创建打开文件
    file=open('a.txt','r',encoding='utf-8')
    # 2.操作文件
    s=file.read()
    print(type(s),s)
    # 3.关闭
    file.close()


# 主程序运行
if __name__=='__main__':
    # my_write() # 调用函数
    my_read()