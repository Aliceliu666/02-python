from cgitb import reset

import wx
class LssClient(wx.Frame):
    def __init__(self,client_name):
        # 调用父类的初始化方法
        # None没有父级窗口
        # id 打开窗口的编号
        # pos 窗口的打开位置
        wx.Frame.__init__(self,None,id=1001,title=client_name+'的客户端界面',pos=wx.DefaultPosition,size=wx.Size(400,450))
        # 创建面板
        pl=wx.Panel(self)
        # 在面板中放入盒子
        box=wx.BoxSizer(wx.VERTICAL) # VERTICAL垂直方向布局
        # 可伸缩的水平布局
        fgz1=wx.FlexGridSizer(wx.HSCROLL) # HSCROLL 水平方向布局

        # 创建两个按钮对象
        conn_btn=wx.Button(pl,size=(200,40),label='连接')
        dis_conn_btn=wx.Button(pl,size=(200, 40),label='断开')

        # 把两个按钮放进可伸缩网格布局中
        fgz1.Add(conn_btn,1,wx.TOP|wx.LEFT)
        fgz1.Add(dis_conn_btn,1,wx.TOP|wx.RIGHT)

        # 把网格布局添到box中
        box.Add(fgz1,1,wx.ALIGN_CENTRE)
        # 只读文本框，显示聊天内容
        self.show_text=wx.TextCtrl(pl,size=(400,210),style=wx.TE_MULTILINE|wx.TE_READONLY)
        box.Add(self.show_text,1,wx.ALIGN_CENTRE)

        # 创建聊天的文本框
        self.chat_text = wx.TextCtrl(pl, size=(400, 210), style=wx.TE_MULTILINE | wx.TE_READONLY)
        box.Add(self.chat_text, 1, wx.ALIGN_CENTRE)

        fgz2 = wx.FlexGridSizer(wx.HSCROLL)  # HSCROLL 水平方向布局
        # 创建两个按钮对象
        reset_btn = wx.Button(pl, size=(200, 40), label='重置')
        send_btn = wx.Button(pl, size=(200, 40), label='发送')
        fgz2.Add(reset_btn, 1, wx.TOP | wx.LEFT)
        fgz2.Add(send_btn, 1, wx.TOP | wx.RIGHT)
        box.Add(fgz2, 1, wx.ALIGN_CENTRE)

        # 将盒子放到面板中
        pl.SetSizer(box)
if __name__ == '__main__':
    # 初始化app()
    app = wx.App()
    # 创建自己的客户端对象
    Client = LssClient('client')
    Client.Show()  # 可以直接改成LssClient('client').show()
    # 循环刷新显示
    app.MainLoop()

