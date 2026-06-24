#多分支结构 if...elif...elif...elif...else

score=eval(input('请输入你的成绩：'))

if score<0 or score>100:
    print('成绩有误')
elif 0<score<60:
    print('不及格')
elif 60<score<70:
    print('及格')
elif 70<score<85:
    print('良好')
else:
    print('优秀')