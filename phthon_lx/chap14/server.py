import wx
class LssServer(wx.Frame):
    def __init__(self):
        wx.Frame.__init__(self,None,id=1002,title='lss服务端界面',pos=wx.DefaultPosition,size=wx.Size(400,450))
        # 窗口放一个面板
        pl=wx.Panel(self)
        # 面板上放一个盒子
        box=wx.BoxSizer(wx.VERTICAL)  # 垂直方向自动播放
        # 可伸缩网格布局
        fgz1=wx.FlexGridSizer(wx.HSCROLL) # 水平方向布局
        # 创建按钮
        start_server_btn=wx.Button(pl,size=(133,40),label='启动服务')
        record_btn=wx.Button(pl,size=(133,40),label='保存聊天记录')
        stop_server_btn=wx.Button(pl,size=(133,40),label='停止服务')

        # 把按钮放到可伸缩网格布局中
        fgz1.Add(start_server_btn,1,wx.TOP)
        fgz1.Add(record_btn,1,wx.TOP)
        fgz1.Add(stop_server_btn,1,wx.TOP)

        # 将可伸缩网格布局放到盒子中
        box.Add(fgz1, 1, wx.ALIGN_CENTRE)

        # 只读多行文本框
        # 只读文本框，显示聊天内容
        self.show_text = wx.TextCtrl(pl, size=(400, 410), style=wx.TE_MULTILINE | wx.TE_READONLY)
        box.Add(self.show_text, 1, wx.ALIGN_CENTRE)

        # 把盒子放到面板中
        pl.SetSizer(box)

if __name__ == '__main__':
          # 初始化app()
          app = wx.App()
          # 创建服务器端界面对象
          server = LssServer()
          server.Show()  # 可以直接改成LssServer().show()
          # 循环刷新显示
          app.MainLoop()
