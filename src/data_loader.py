import pandas as pd

def load_data(file_path):
    orders = pd.read_excel(file_path, sheet_name="订单表")
    inventory = pd.read_excel(file_path, sheet_name="库存表")
    transport = pd.read_excel(file_path, sheet_name="运输记录表")
    return orders, inventory, transport

def query_orders(orders, status=None, city=None, carrier=None):
    result = orders.copy()
    if status:
        result = result[result["订单状态"] == status]
    if city:
        result = result[result["发货城市"] == city]
    if carrier:
        result = result[result["承运商"] == carrier]
    return result

def query_inventory(inventory, warehouse=None, status=None):
    result = inventory.copy()
    if warehouse:
        result = result[result["仓库名称"] == warehouse]
    if status:
        result = result[result["库存状态"] == status]
    return result