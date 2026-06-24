import json
# 1.准备高维数据
lst=[
    {'name':'lily','age':18,'score':96},
    {'name':'lisa','age':18,'score':90},
    {'name':'anna','age':19,'score':98},
]

print(type(lst))
print(lst)
# 编码
s=json.dumps(lst,ensure_ascii=False,indent=4)  # ensure_ascii这个参数可以正常显示中文，indent增加数据的缩进增加美观性；JSON格式的字符串更有可读性
print(type(s))  # 编码 list--->str,列表中是字典
print(s)



# 读取-->解码
lst2=json.loads(s)
print(type(lst2))
print(lst2)

# 编码到文件中
with open('student.txt','w') as f:
    json.dump(lst,f,ensure_ascii=False,indent=4)


# 解码到程序
with open('student.txt','r') as f:
    lst3=json.load(f)    # 直接到列表类型
    print(type(lst3),lst3)
