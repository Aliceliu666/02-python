# 1、使用socket类创建一个套接字对象
# 2、使用bind((ip,port))方法绑定IP地址和端口号
# 3、使用listen()方法开始TCP监听
# 4、使用accept()方法等待客户端连接
# 5、使用recv()/send()方法接收/发送数据
# 6、使用close()关闭套接字
from socket import socket,AF_INET,SOCK_STREAM
# AF_INET // 用于Internet之间的协议编程
# SOCK_STREAM //表示用TCP协议编程

# 1)创建socket对象
server_socket=socket(AF_INET,SOCK_STREAM)
# 2)创建IP地址和端口
ip='127.0.0.1'
port=8080
server_socket.bind((ip,port))

# 3)使用listen()监听
server_socket.listen()
print('服务器已启动，Waiting for connection...')

# 4)等待客户端连接
client_socket,client_address=server_socket.accept() #系列解包赋值

# 5)接收来自服务端的数据
data=client_socket.recv(1024)
print('客户端发送过来的数据为：',data.decode('utf-8')) # 要求客户端发送过来的数据使用utf-8进行解码

# 6)关闭socket
server_socket.close()
#client_socket.close()


