import streamlit as st
import os
from openai import OpenAI
from datetime import datetime
from logger import get_logger
from api_client import save_session, load_sessions, load_session, delete_session
from ui import render_sidebar, render_chat_messages, render_chat_input

logger = get_logger(__name__)

# 页面配置
st.set_page_config(
    page_title="AI智能伴侣",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)


# 生成会话名称
def generate_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


# 确认删除对话框
@st.dialog("确认删除")
def confirm_delete(session_name):
    st.warning(f"确定要删除会话「{session_name}」吗？")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("确认删除", type="primary"):
            if delete_session(session_name):
                if session_name == st.session_state.current_session:
                    st.session_state.messages.clear()
                    st.session_state.current_session = generate_session_name()
                st.rerun()
    with col2:
        if st.button("取消"):
            st.rerun()


st.title("AI智能伴侣")
try:
    st.logo("resources/logo.png")
except:
    pass

# 系统提示词
system_prompt = """
        你叫 %s，现在是用户的真实伴侣，请完全代入伴侣角色。
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容, 要充分体现伴侣的性格特征
        伴侣性格：
            - %s
        你必须严格遵守上述规则来回复用户。
"""

# 初始化
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'nick_name' not in st.session_state:
    st.session_state.nick_name = "小甜甜"
if 'nature' not in st.session_state:
    st.session_state.nature = "活泼开朗的东北姑娘"
if 'current_session' not in st.session_state:
    st.session_state.current_session = generate_session_name()

logger.info("=" * 50)
logger.info("Streamlit 前端启动")
logger.info("=" * 50)

# 渲染聊天消息
render_chat_messages(st.session_state.messages, st.session_state.current_session)

# AI 客户端
client = OpenAI(api_key=os.environ.get('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

# 渲染侧边栏，获取用户操作
session_list = load_sessions()
action = render_sidebar(
    session_list,
    st.session_state.current_session,
    st.session_state.nick_name,
    st.session_state.nature
)

# 处理侧边栏操作
if action:
    if action == "new_session":
        if st.session_state.messages:
            save_session(
                st.session_state.current_session,
                st.session_state.nick_name,
                st.session_state.nature,
                st.session_state.messages
            )
            st.session_state.messages.clear()
            st.session_state.current_session = generate_session_name()
            st.rerun()

    elif action[0] == "load_session":
        session_name = action[1]
        if st.session_state.current_session and st.session_state.messages:
            save_session(
                st.session_state.current_session,
                st.session_state.nick_name,
                st.session_state.nature,
                st.session_state.messages
            )
        data = load_session(session_name)
        if data:
            st.session_state.messages = data["messages"]
            st.session_state.nick_name = data["nick_name"]
            st.session_state.nature = data["nature"]
            st.session_state.current_session = session_name
            st.rerun()

    elif action[0] == "delete_session":
        confirm_delete(action[1])

    elif action[0] == "update_info":
        new_nick, new_nature = action[1], action[2]
        if new_nick and new_nick != st.session_state.nick_name:
            st.session_state.nick_name = new_nick
            if st.session_state.messages:
                save_session(
                    st.session_state.current_session,
                    st.session_state.nick_name,
                    st.session_state.nature,
                    st.session_state.messages
                )
            st.rerun()
        if new_nature and new_nature != st.session_state.nature:
            st.session_state.nature = new_nature
            if st.session_state.messages:
                save_session(
                    st.session_state.current_session,
                    st.session_state.nick_name,
                    st.session_state.nature,
                    st.session_state.messages
                )
            st.rerun()

# 聊天输入
prompt = render_chat_input()
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("assistant"):
        with st.spinner("正在思考中..."):
            response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": system_prompt % (
                        st.session_state.nick_name,
                        st.session_state.nature
                    )},
                    *st.session_state.messages
                ],
                stream=True
            )

            response_message = st.empty()
            full_response = ""
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    full_response += chunk.choices[0].delta.content
                    response_message.write(full_response)

            st.session_state.messages.append({"role": "assistant", "content": full_response})
            save_session(
                st.session_state.current_session,
                st.session_state.nick_name,
                st.session_state.nature,
                st.session_state.messages
            )
            st.rerun()
