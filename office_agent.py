import os
import requests
import streamlit as st
from dotenv import load_dotenv

# 页面配置（必须放第一行）
st.set_page_config(
    page_title="办公自动化Agent",
    page_icon="📋",
    layout="wide",
)

# 样式：浅蓝色背景 + 所有文字黑色 + 浅紫色按钮
st.markdown("""
    <style>
    /* 浅蓝色背景 */
    .stApp {
        background-color: #e6f2ff;
    }

    /* 浅紫色按钮 */
    .stButton>button {
        background-color: #b388ff;
        color: white !important;
        border-radius: 8px;
        padding: 0.5rem 1rem;
        font-size: 16px;
    }

    /* 输入框样式 + 内部文字黑色 */
    .stTextArea textarea {
        background-color: white;
        border: 1px solid #b3d9ff;
        border-radius: 8px;
        color: #000000 !important;
    }

    /* 下拉框样式 */
    .stSelectbox {
        background-color: white;
        border-radius: 8px;
    }

    /* 所有标题黑色 */
    h1 {
        color: #000000 !important;
    }

    /* 所有标签文字黑色（选择功能、输入内容） */
    label {
        color: #000000 !important;
        font-weight: 500 !important;
    }

    /* 生成结果文字 → 强制黑色 */
    .stMarkdown, .stMarkdown p, .stMarkdown div {
        color: #000000 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 加载API密钥
load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")

# 调用AI
def call_tongyi(prompt):
    url = "https://dashscope.aliyuncs.com/api/v1/services/aigc/text-generation/generation"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "qwen-turbo",
        "input": {"messages": [{"role": "user", "content": prompt}]}
    }
    response = requests.post(url, headers=headers, json=data)
    return response.json()["output"]["text"]

# 功能选择
def generate_content(option, text):
    if option == "生成待办清单":
        prompt = f"请把下面的内容整理成结构化待办清单，按时间顺序排列，分时段标注，并加上截止时间提醒：{text}"
    elif option == "生成周报":
        prompt = f"根据以下工作记录，生成一份格式规范、语言正式的周报，包含本周工作内容、问题与反思、下周计划三部分：{text}"
    elif option == "提炼会议纪要":
        prompt = f"根据以下会议录音/记录内容，提炼出关键信息，包括会议主题、参会人员、讨论事项、决议和待办事项：{text}"
    return call_tongyi(prompt)

# 界面
st.title("📋 办公自动化Agent")
option = st.selectbox("选择功能", ["生成待办清单", "生成周报", "提炼会议纪要"])
text = st.text_area("输入内容（工作安排/记录/会议内容）")

if st.button("生成", type="primary"):
    with st.spinner("正在生成中..."):
        result = generate_content(option, text)
        st.divider()
        st.subheader("生成结果")
        st.write(result)