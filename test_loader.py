from src.data_loader import load_data, query_orders, query_inventory

orders, inventory, transport = load_data("data/logistics_sample_data.xlsx")

# 测试1：查异常订单
print("=== 异常订单 ===")
print(query_orders(orders, status="异常")[["订单编号", "发货城市", "承运商"]].head())

# 测试2：查库存不足
print("\n=== 库存不足 ===")
print(query_inventory(inventory, status="库存不足")[["仓库名称", "货物类型", "当前库存(件)"]])