def happy_birthday(name, age):
    print('祝'+name+str(age)+'岁'+'生日快乐')



#调用
#happy_birthday(18,'lisa') #TypeError: can only concatenate str (not "int") to str

happy_birthday('lisa',18)
