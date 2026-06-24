def write_fun():
    with open('aa.txt','w',encoding='utf-8') as f:
        f.write('2022北京冬奥会欢迎您')


def read_fun():
    with open('aa.txt','r',encoding='utf-8') as f:
        print(f.read())


def copy_fun(src_file,target_file):
    with open(src_file,'r',encoding='utf-8') as f:
        with open(target_file,'w',encoding='utf-8') as f2:  #复制：先读后写
            f2.write(f.read())  # 将读取的内容直接写入文件


if __name__ == '__main__':
    write_fun()
    read_fun()
    #文件复制
    copy_fun('aa.txt','./dd.txt')


