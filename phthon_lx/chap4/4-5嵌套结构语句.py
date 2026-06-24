answer=input('请问，你喝酒了吗')

if answer=='y':
    proof=eval(input('请输入酒精含量：'))
    if proof<20:
        print('未酒驾')
    elif 20<proof<80:
        print('构成酒驾，请不要开车')
    elif 80<proof:
        print('已达到醉驾标准，需要拘留')
else:
    print('你可以走了')