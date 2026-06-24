# 需求：定义学生类Student，包含姓名，年龄，性别，分数四个属性，提供一个用于学生信息输出的方法info(self)。编写测试发吗，使用循环录入5为学生信息，
# 由于录入的徐盛信息中间使用’#‘进行分割，所以需要使用字符串split()方法进行劈分，使用劈分的信息创建学生对象，使用列表存储学生信息，最后使用循环遍历
# 列表，调用对象info()方法输出学院信息
class Student(object):
    def __init__(self,name,age,gender,score):
        self.name=name
        self.age=age
        self.gender=gender
        self.score=score

    def info(self):
        print(self.name,self.age,self.gender,self.score)

print('请输入5位学生信息：（姓名#年龄#性别#成绩）')
lst=[] # 用于存储5位学生的信息
for i in range(1,6):
    s=input(f'请输入第{i}位的学生信息及成绩：')
    s_lst=s.split('#')  # 在s_lst这个列表中索引0为姓名，索引1为年龄，索引2为性别，索引3为成绩

    # 创建学生对象
    stu=Student(s_lst[0],s_lst[1],s_lst[2],s_lst[3])
    # 将学生对象添加到列表中
    lst.append(stu)

# 遍历列表。调用学生对象的info方法
for item in lst: # item数据类型是Student
    item.info()