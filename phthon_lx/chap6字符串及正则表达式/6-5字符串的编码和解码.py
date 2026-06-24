s='伟大的中国梦'

# str-->byte(字符串-->二进制) 编码
scode=s.encode(errors='replace') #默认编码格式是utf-8，因为utf-8一个中文占3个字节
print(scode)

scode_gbk=s.encode('gbk',errors='replace') #gbk格式一个中文占2个字节
print(scode_gbk)

#编码中出错的问题 strict/ignore/replace
s2='耶✌'
s2code=s2.encode('gbk',errors='replace')
print(s2code)

#解码过程 byte-->str
print(scode.decode('gbk'))
print(bytes.decode(scode,'utf-8'))
print(bytes.decode(scode_gbk,'gbk'))