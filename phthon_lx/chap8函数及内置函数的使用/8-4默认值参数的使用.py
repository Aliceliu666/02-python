def happy_birthday(name='alice', age=18):
    print('祝'+name+str(age)+'岁'+'生日快乐')



#调用
happy_birthday()
happy_birthday('Echo')
happy_birthday(age=18) #关键字传参


def fun(a,b=2):  #a是位置参数，b是默认参数
    pass

#def fun2(a=2,b):  #报错   ，当位置参数和默认参数同时存在的时候，位置参数在后会报错
    pass


#当位置参数和默认参数同时存在的时候，遵循位置参数在前，默认参数在后