import pandas as pd

# 读取文件
df_orders = pd.read_excel("logistics_sample_data.xlsx", sheet_name="订单表")
df_inventory = pd.read_excel("logistics_sample_data.xlsx", sheet_name="库存表")

# 练习1：看看数据长什么样
print(df_orders.head())

# 练习2：筛选——找出所有"异常"订单
abnormal = df_orders[df_orders["订单状态"] == "异常"]
print(abnormal)

# 练习3：筛选——找出上海发出的订单
shanghai = df_orders[df_orders["发货城市"] == "上海"]
print(len(shanghai))   # 一共几条？

# 练习4：统计——每个承运商各有多少订单？
print(df_orders.groupby("承运商")["订单编号"].count())

# 练习5：统计——上海仓的库存情况
sh_inv = df_inventory[df_inventory["仓库名称"] == "上海仓"]
print(sh_inv[["货物类型", "当前库存(件)", "库存状态"]])