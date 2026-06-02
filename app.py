import streamlit as st
import sys
sys.path.insert(0, "src")
from agent import ask

st.set_page_config(page_title="物流问答助手", page_icon="🚚")
st.title("🚚 智能物流问答助手")
st.caption("基于真实数据，用自然语言查询库存、订单、运输情况")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("请输入你的问题，例如：上海仓库存情况怎么样？"):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("查询中..."):
            answer = ask(question)
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})