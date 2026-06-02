import os
from openai import OpenAI
from dotenv import load_dotenv
from data_loader import load_data, query_orders, query_inventory
load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

orders, inventory, transport = load_data("data/logistics_sample_data.xlsx")

def ask(question):
    # 生成各仓库库存详情
    inventory_detail = inventory.groupby(["仓库名称", "货物类型"])[["当前库存(件)", "库存状态"]].first().to_string()
    
    # 异常订单详情
    abnormal_orders = query_orders(orders, status="异常")[["订单编号", "发货城市", "收货城市", "承运商", "货物类型"]].to_string()

    data_summary = f"""
你是一个物流数据分析助手，以下是完整的实时数据，请根据数据直接回答问题，不要说"建议查询"之类的话。

【库存详情】
{inventory_detail}

【异常订单列表】
{abnormal_orders}

【基本统计】
- 订单总数：{len(orders)}条
- 异常订单：{len(query_orders(orders, status="异常"))}条
- 库存不足条目：{len(query_inventory(inventory, status="库存不足"))}条

用户问题：{question}
"""
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[{"role": "user", "content": data_summary}]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    print("物流问答助手已启动，输入 exit 退出")
    while True:
        question = input("\n你的问题：")
        if question.lower() == "exit":
            break
        print("\n助手：", ask(question))