from my_info import *
from introduce import *
# 导入模块中具有同名的函数和变量，后导入的会将之前导入的进行覆盖
info()


# 如果不想覆盖，可以使用import方式导入模块
import my_info
import introduce
my_info.info()  # 调用my_info模块里的info函数
introduce.info()