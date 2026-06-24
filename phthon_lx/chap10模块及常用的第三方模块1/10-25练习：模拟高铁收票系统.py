# 需求：假设高铁一节车厢的座位数是6行，每行有5列，每个座位初始显示‘有票’，用户输入座位位置(如，4,3)后，按回车，则该座位显示为已售，使用第三方模块prettytable
import prettytable as pt


# 显示座位
def show_ticket(row_nun):
    tb = pt.PrettyTable()  # 创建一张表格
    # 设置表格标题（表格的抬头部分）
    tb.field_names = ['行号', '座位1', '座位2', '座位3', '座位4', '座位5']

    #遍历有票
    for i in range(1, row_nun + 1):
        lst = [f'第{i}行', '有票', '有票', '有票', '有票', '有票']
        tb.add_row(lst)  # add_row这个方法把数据放进lst
    print(tb)


# 订票
def order_ticket(row_nun, row, colum):
    tb = pt.PrettyTable()
    # 重新绘制表格
    tb.field_names = ['行号', '座位1', '座位2', '座位3', '座位4', '座位5']
    for i in range(1, row_nun + 1):
        if int(row) == 1:
            lst = [f'第{i}行', '有票', '有票', '有票', '有票', '有票']
            lst[int(colum)] = '已售'
            tb.add_row(lst)
        else:
            lst = [f'第{i}行', '有票', '有票', '有票', '有票', '有票']
            tb.add_row(lst)
    print(tb)


if __name__ == '__main__':
    row_num = 6
    show_ticket(row_num)

    # 开始售票
    choose_num = input('请输入选择的座位，如4,3表示第四排第三列:')
    row, colum = choose_num.split(',')  # 系列解包赋值choose_num解成row、colum
    order_ticket(row_num, row, colum)
