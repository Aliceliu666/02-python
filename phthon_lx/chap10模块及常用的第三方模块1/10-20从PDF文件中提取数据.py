import pdfplumber

# 打开pdf文件
with pdfplumber.open('25N4-AUD-SWRS.pdf') as pdf:
    for i in pdf.pages: # 遍历pdf文件的页数，它是一个遍历对象
        print(i.extract_text())    # extract_text()这个方法可以提取内容
        print(f'-----------第{i.page_number}页结束----------')

