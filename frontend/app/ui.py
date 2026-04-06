import streamlit as st

def render_sidebar(session_list, current_session, nick_name, nature):
    """渲染侧边栏，返回用户操作"""
    with st.sidebar:
        st.subheader("AI控制面板")

        # 新建会话
        if st.button("新建会话", icon="✏️", width="stretch"):
            return "new_session"

        # 会话历史
        st.text("历史会话")
        if not session_list:
            st.info("暂无历史会话，点击「新建会话」开始聊天", icon="💬")
        else:
            for session in session_list:
                col1, col2 = st.columns([4, 1])
                with col1:
                    if st.button(session, icon="📝", width="stretch", key=f"load_{session}",
                                 type="primary" if session == current_session else "secondary"):
                        return ("load_session", session)
                with col2:
                    if st.button("", icon="❌️", width="stretch", key=f"delete_{session}"):
                        return ("delete_session", session)

        st.divider()
        st.subheader("伴侣信息")

        # 昵称修改
        new_nick = st.text_input("昵称", placeholder="请输入昵称", value=nick_name)
        # 性格修改
        new_nature = st.text_area("性格", placeholder="请输入性格", value=nature)

        return ("update_info", new_nick, new_nature)

    return None

def render_chat_messages(messages, current_session):
    """渲染聊天消息"""
    st.text(f"会话名称: {current_session}")
    for message in messages:
        st.chat_message(message["role"]).write(message["content"])

def render_chat_input():
    """渲染聊天输入框，返回用户输入"""
    return st.chat_input("请输入你的问题")