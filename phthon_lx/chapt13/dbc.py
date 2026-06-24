import cantools

# 加载 DBC
db = cantools.database.load_file('D:/Project/01 Zeekr/04 EX1H-G/dbc/ZSDB226200_EX1H_G_High_Private_INFO_CANFD_V1.dbc')

# 查看所有报文
for msg in db.messages:
    print(f"ID: {msg.frame_id}, 名称: {msg.name}, 长度: {msg.length}")
    # 查看信号
    for sig in msg.signals:
        print(f"  信号: {sig.name}, 起始位: {sig.start}, 长度: {sig.length}")
        print(f"    因子: {sig.scale}, 偏移: {sig.offset}, 单位: {sig.unit}")

# 解析原始 CAN 数据（示例：ID=123，数据字节）
raw_data = bytes([0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x09, 0xC4])
decoded = db.decode_message(90, raw_data)
print("解析结果:", decoded)  # 如 {'Speed': 250.0}