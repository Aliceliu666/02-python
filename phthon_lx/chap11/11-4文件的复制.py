import shutil


def copyfile(src, new_path):
    # 文件的复制就是边读边写的操作
    #1.打开源文件
    file1=open(src,'rb')
    #2.打开目标文件
    file2=open(new_path,'wb')
    # 开始复制
    s=file1.read()  # 源文件读取所有
    file2.write(s)  # 目标文件写入所有

    # 4.关闭
    file2.close()
    file1.close()  #先打开的后关，后打开的先关

if __name__=='__main__':
    src='./baidu.jpg' # . 代表的是当前目录
    new_path='../chap10模块及常用的第三方模块1/copy_baidu.jpg'  # ..表示上级目录，相当于windows里的后退
    copyfile(src,new_path)
    print('文件复制完毕')
