import streamlit as st

st.set_page_config(page_title="测试应用", page_icon="🧪")

st.title("🧪 Streamlit自动部署测试")
st.write("这是一个测试应用，用于验证AI自动部署流程。")

name = st.text_input("你的名字：")
if name:
    st.success(f"你好，{name}！")

st.markdown("---")
st.caption("由小二自动创建和部署 🦦")
