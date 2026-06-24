import requests
import openpyxl

url='https://www.baidu.com/img/PCtm_d9c8750bed0b3c7d089fa7d55720d6cf.png'

res=requests.get(url)
# res.encoding='utf-8'
# print(res.text)

# 把图片保存 到本地
with open('log.png','wb') as file:
    file.write(res.content)