import matplotlib.pyplot as plt
import pandas as pd
df=pd.read_excel('水电燃气费.xlsx')
#print(df)

# 解决中文乱码
plt.rcParams['font.sans-serif']=['SimHei']

# 设置画布的发小
plt.figure(figsize=(10,6))

labels=df['月份']
m=df['电费']
#print(labels)
#print(m)

# 绘制饼图
plt.pie(m, labels=labels, autopct='%1.0f%%', startangle=90)

# 设置x,y轴刻度一致
plt.axis('equal')
plt.title('2025年各月份水费占比')

# 显示饼图
plt.show()
