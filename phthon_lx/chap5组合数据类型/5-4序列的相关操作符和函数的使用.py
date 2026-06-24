from operator import index

s='helloworld'
print('h在helloworld中存在','h' in s)
print('q在helloworld中存在','q' in s)

#not in
print('h在helloworld中不存在','h' not in s)
print('q在helloworld中不存在','q' not in s)

#相关内置函数
print('len()',len(s))
print('max()',max(s))
print('min()',min(s))

#序列对象的方法，使用序列名称，大点调用
print('',s.index('w'))  #w在s中第一次出现的索引位置
print('',s.count('l'))  #l在s中出现的次数