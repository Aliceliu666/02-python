#isdigit()十进制的阿拉伯数字
print('123'.isdigit()) #True
print('一二三'.isdigit()) #False
print('0b1010'.isdigit()) #False
print('ⅠⅡⅢ'.isdigit()) #False
print('*'*50)

#isnumeric所有字符都是数字
print('123'.isnumeric()) #True
print('一二三'.isnumeric()) #True
print('0b1010'.isnumeric()) #False
print('ⅠⅡⅢ'.isnumeric()) #True
print('壹贰叁'.isnumeric()) #True
print('*'*50)

# isalpha 所有字符都是字母(包括中文)
print('hello你好'.isalpha()) #True
print('hello你好123'.isalpha())#False
print('hello你好一二三'.isalpha()) #True
print('hello你好ⅠⅡⅢ'.isalpha()) #False
print('hello你好0b1010'.isalpha()) #False
print('hello你好壹贰叁'.isalpha()) #True
print('*'*50)


# 'isalnum' 所有字符都是数字或者字母
print('hello你好'.isalnum()) #True
print('hello你好123'.isalnum()) #True
print('hello你好一二三'.isalnum()) #True
print('hello你好ⅠⅡⅢ'.isalnum()) #True
print('hello你好0b1010'.isalnum()) #True
print('hello你好壹贰叁'.isalnum()) #True
print('*'*50)

## islower isupper判断字符大小写
print('HelloWorld'.islower()) #False
print('helloworld'.islower()) #True
print('HELLO你好'.islower()) #True
print('*'*50)
print('HelloWorld'.isupper()) #False
print('HELLOWORLD'.isupper())  #True
print('HELLO你好'.isupper()) #True
print('*'*50)

#istitle 判断所有字符都是首字母大写
print('Hello'.istitle()) #True
print('helloWorld'.istitle()) #False
print('Helloworld'.istitle()) #True
print('Hello World'.istitle())  #True
print('Hello world'.istitle()) #False
print('*'*50)

#isspace 判断空白字符
print('-'.isspace())  #False
print(' '.isspace())  #True
print('\t'.isspace()) #True
print('\n'.isspace()) #True

print('----------以上都是布尔类型判断-----------')