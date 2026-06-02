# 智能物流问答助手

基于 **DeepSeek API + RAG 架构** 的智能物流问答系统，支持用自然语言查询库存、订单和运输情况。

## 功能

- 查询各仓库实时库存详情（含库存状态、货物类型、库存数量）
- 筛选异常订单列表
- 统计订单总量、异常订单数、库存不足条目等关键指标
- 基于真实数据的自然语言问答

## 技术栈

- **LLM**: DeepSeek Chat (deepseek-chat)
- **前端**: Streamlit
- **数据处理**: Pandas
- **架构**: RAG（检索增强生成），将 Excel 数据转为结构化的 prompt 上下文，由 LLM 推理回答

## 快速开始

```bash
# 1. 安装依赖
pip install streamlit pandas openai python-dotenv

# 2. 配置环境变量
cp .env.example .env
# 编辑 .env，填入你的 DeepSeek API Key

# 3. 启动 Web 界面
streamlit run app.py
```

命令行模式：

```bash
python src/agent.py
```

## 项目结构

```
logistics-rag-agent/
├── app.py                  # Streamlit Web 应用
├── practice.py             # Pandas 入门练习脚本
├── test_loader.py          # 数据加载测试
├── src/
│   ├── agent.py            # RAG Agent 主逻辑
│   └── data_loader.py      # 数据加载与查询模块
└── data/
    └── logistics_sample_data.xlsx  # 物流样本数据
```

## 数据说明

物流样本数据包含三个 Sheet：

| Sheet | 内容 |
|-------|------|
| 订单表 | 订单编号、发货/收货城市、承运商、货物类型、订单状态 |
| 库存表 | 仓库名称、货物类型、当前库存(件)、库存状态 |
| 运输记录表 | 运输记录详情 |

## 环境变量

在 `.env` 中配置：

```
DEEPSEEK_API_KEY=your_api_key_here
```
