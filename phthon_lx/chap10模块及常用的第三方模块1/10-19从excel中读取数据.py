import openpyxl



# 打开工作铺
workbook=openpyxl.load_workbook('景区天气.xlsx')

# 打开工作表
sheet=workbook['景区天气']

# 表格数据是一个二维列表，先遍历行，再遍历列
lst=[] #存储行数据的地方
for row in sheet.iter_rows():
    sublst=[] # 存储单元格数据
    for cell in row: # cell单元格
        sublst.append(cell.value)
    lst.append(sublst)

for item in lst:
    print(item)