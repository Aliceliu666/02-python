# 存储和读取一维数据 (可以使用列表、元素或集合)
import csv


def my_write():
    # 创建一个一维数据
    lst=['张三','李四','王五','赵六','雪琪']
    # 创建文件
    with open('student.csv','w',encoding='utf-8') as file:
        file.write(','.join(lst))  # 用将列表转换成字符串写入文件


def my_read():
    with open('student.csv','r',encoding='utf-8') as file:
        s=file.read()
        lst=s.split(',')  # 使用split方法将列表里的内容分隔开
        print(lst)

# 二维数据的存储和写入
def my_write_table():
    lst=[
        ['商品名称','单价','采购数量'],
        ['水杯','120','20'],
        ['鼠标','89','100']
         ]
    with open('table.csv','w',encoding='utf-8') as file:
        for item in lst: # 一行一行写入需要for循环，item数据类型是列表
            line=','.join(item)
            file.write(line)
            file.write('\n')
def my_read_table():
    data=[] # 新建空列表用于存储读取的数据
    with open('table.csv','r',encoding='utf-8') as file:
        lst=file.readlines()  # 读取的是每一行就是列表中的一个元素
        #print(lst,type(lst))
        for item in lst:  # line是字符串
            new_lst=item[:len(item)-1].split(',')    # 切片 减1是减掉\n 这个结果是列表
            data.append(new_lst)
    print(data)




if __name__ == '__main__':
     # my_write()
     # my_read()
     # my_write_table()
     my_read_table()


# 注意类型转换：写入的时候把列表转成字符串；读取的时候把字符串转成列表