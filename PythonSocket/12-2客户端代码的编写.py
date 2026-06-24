import socket
# 1)创建socket类对象
client_socket = socket.socket()

# 2)IP地址和主机端口，向服务器发送连接的请求
ip='127.0.0.1'
port=8080
client_socket.connect((ip, port))
print('--------与服务器连接建立成功---------')


# 3)发送数据
client_socket.send('hello'.encode('utf-8'))

# 4)关闭
client_socket.close()
print('发送完毕')
