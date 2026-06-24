# 导入模块
from pyecharts import options as opts
from pyecharts.charts import Pie
from pyecharts.faker import Faker

# 准备数据
lst=[['一月',20.56],['二月',27.5],['三月',1800],['四月',100],['五月',28],['六月',76],['七月',33],['八月',44],['九月',56.9],['十一月',109],['十二月',210]]


c = (
    Pie()
    #.add("", [list(z) for z in zip(Faker.choose(), Faker.values())])
    .add("", lst)
    .set_global_opts(title_opts=opts.TitleOpts(title="2025年各月份水费占比"))
    .set_series_opts(label_opts=opts.LabelOpts(formatter="{b}: {c}"))
    .render("2025电费.html")
)
# print([list(z) for z in zip(Faker.choose(), Faker.values())])