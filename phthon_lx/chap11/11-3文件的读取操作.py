def my_read(filename):
    # 打开
    file=open(filename,'w+',encoding='utf-8')
    # 操作
    file.write('你好啊') # 写入完成，文件的指针在最后
    # seek 修改文件指针的位置
    file.seek(0)

    # 读取全部
   # s=file.read() # 读取全部

    # 读取指定个数
    #s=file.read(1)     # 1代表一个字符
    #s=file.readline()  # 读取一行数据
    #s=file.readline(1)  # 读取一行中的1个字符
    #s=file.readlines()  # 读取所有，一行为；列表中的一个元素，s是列表类型

    # 读取’好啊‘,utf-8一个中文占三个字节
    file.seek(3)  # 3三个字节
    s=file.read()
    print(type(s),s)

    # 关闭
    file.close()

if __name__=='__main__':
    my_read('d.txt')