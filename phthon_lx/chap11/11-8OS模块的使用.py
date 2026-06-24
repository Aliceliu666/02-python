import os
from os import removedirs

print('获取当前工作路径',os.getcwd())
lst=os.listdir('.')
print('当前路径下的所有目录及文件',lst)
print('指定路径下所有的目录及文件',os.listdir('D:\Project'))


# 创建目录
#os.mkdir('好好学习python')  # FileExistsError: [WinError 183] 当文件已存在时，无法创建该文件。: '好好学习python'

# 创建多层级目录
#os.makedirs('./aa/bb/cc')

# 删除目录
#os.rmdir('./好好学习python') #删除不存在的目录报错 FileNotFoundError: [WinError 2] 系统找不到指定的文件。: './好好学习python'

# 删除多层级目录
#os.removedirs('./aa/bb/cc')

# 改变当前的工作路径
#os.chdir('')

# 遍历目录树
for dirs,dirlst,filelist in os.walk('D:\Project'):
    print(dirs)
    print(dirlst)
    print(filelist)
    print('--------------------')

