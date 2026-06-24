def happy_birthday(name, age):
    print('祝'+name+str(age)+'岁'+'生日快乐')


#关键字传参
happy_birthday(age=18,name='alice')


#位置传参、关键字传参可以一起使用，但需要遵循位置传参在前，关键字传参在后