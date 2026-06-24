import os
# 删除文件
#os.remove('a.txt') # FileNotFoundError: [WinError 2] 系统找不到指定的文件。: 'a.txt'

# 重命名
#os.rename('aa.txt','newaa.txt')

#转换时间的格式
import time
def date_format(longtime):
    s=time.strftime('%Y-%m-%d %H:%M:%S',time.localtime(longtime))
    return s
# 获取文件信息
info=os.stat('./student.txt')
print(type(info))
print(info)

print('最近一次访问时间：',date_format(info.st_atime))
print('在windows系统中显示的文件创建时间：',date_format(info.st_ctime))
print('最后一次的修改时间：',date_format(info.st_mtime))
print('查看文件大小(单位是字节)',info.st_size)


# 启动路径的文件
#os.startfile('calc.exe')

# 启动python解释器
os.startfile(r'C:\Users\69990038\AppData\Local\Programs\Python\Python311\python.exe')