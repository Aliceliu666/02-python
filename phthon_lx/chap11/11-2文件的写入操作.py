def my_write(s):
    # 打开(创建)文件
    file=open('b.txt','a',encoding='utf-8')
    # 写入内容
    file.write(s)
    file.write('\n')  # 换行
    # 关闭文件
    file.close()

# 定义写入列表的函数
def my_write_lst(file,lst):
    # 打开文件
    f=open(file,'a',encoding='utf-8')
    # 操作文件
    f.writelines(lst)
    # 关闭
    f.close()




if __name__=='__main__':
    # my_write('hello')
    # my_write('world')
    lst=['姓名\t','年龄\t','成绩\n','lisa\t','18\t','98']
    my_write_lst('c.txt',lst)