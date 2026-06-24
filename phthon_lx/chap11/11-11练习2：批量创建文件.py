# 需求：在指定的路径newdir下批量创建指定个数的目录(文件夹)，如果newdir目录不存在，则创建
import os
import os.path
def mkdirs(path,num):
    for item in range(1,num+1):
        os.mkdir(path+'/'+str(item))  #item由整数转成字符串


if __name__ == '__main__':

    path='./newdir'
    if not os.path.exists(path):
        os.mkdir(path)
    num=eval(input('请输入要创建的目录个数：'))
    mkdirs(path,num)

