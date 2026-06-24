from PIL import Image

# 加载图片
im=Image.open('baidu.jpg')
#print(type(im),im)

# 提取RGBA图像的颜色通道，返回结果是图像的副本
r,g,b,a=im.split()
print(r)
print(g)
print(b)


# 合并通道
om=Image.merge(mode='RGB',bands=(r,b,g))
om.save('new_baidu.jpg')



#img=Image.new('RGB',(256,256),'white')