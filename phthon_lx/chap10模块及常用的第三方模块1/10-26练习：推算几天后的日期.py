# 需求：编写一个程序，输入开始日期和间隔天数，可以推算出结束日期，使用内置函数datetime模块
import datetime
# 输入 日期的函数
def input_date():
    inputdate=input('请输入开始日期：(20281001)后按回车:')
    datestr=inputdate[0:4]+'-'+inputdate[4:6]+'-'+inputdate[6:]
    #类型转化
    dt=datetime.datetime.strptime(datestr,'%Y-%m-%d')
    return dt

# 主程序运行
if __name__=='__main__':
#    print(input_date())
    date=input_date()
    # 输入间隔天数
    in_num=eval(input('请输入间隔天数:'))
    date=date+datetime.timedelta(days=in_num)
    print('您推算的日期是：',date)

