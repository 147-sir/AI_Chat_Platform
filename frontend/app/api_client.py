import requests
import streamlit as st
from frontend.app.logger import get_logger

logger = get_logger(__name__)

API_BASE_URL = "http://localhost:8000/api"


def save_session(session_name, nick_name, nature, messages):
    """保存会话到后端（自动判断创建还是更新）"""
    try:
        logger.info(f"保存会话: {session_name}, 消息数: {len(messages)}")

        # 准备数据
        data = {
            "session_name": session_name,
            "nick_name": nick_name,
            "nature": nature,
            "messages": messages
        }

        # 先检查会话是否存在
        check_response = requests.get(f"{API_BASE_URL}/conversations/{session_name}", timeout=10)

        if check_response.status_code == 200:
            # 会话存在，用 PUT 更新
            logger.info(f"会话存在，执行更新: {session_name}")
            response = requests.put(
                f"{API_BASE_URL}/conversations/{session_name}",
                json=data,
                timeout=10
            )
        else:
            # 会话不存在，用 POST 创建
            logger.info(f"会话不存在，执行创建: {session_name}")
            response = requests.post(
                f"{API_BASE_URL}/conversations",
                json=data,
                timeout=10
            )

        if response.status_code in [200, 201]:
            logger.info(f"会话保存成功: {session_name}")
            return True
        else:
            logger.error(f"会话保存失败: {session_name}, status: {response.status_code}")
            return False

    except Exception as e:
        logger.error(f"保存会话异常: {e}")
        st.error(f"保存失败: {e}")
        return False


def load_sessions():
    """从后端加载所有会话列表"""
    try:
        logger.info("加载会话列表")
        response = requests.get(f"{API_BASE_URL}/conversations", timeout=10)
        if response.status_code == 200:
            sessions = [c["session_name"] for c in response.json()]
            logger.info(f"加载到 {len(sessions)} 个会话")
            return sessions
        return []
    except Exception as e:
        logger.error(f"加载会话列表异常: {e}")
        st.error(f"加载会话列表失败: {e}")
        return []


def load_session(session_name):
    """从后端加载指定会话"""
    try:
        logger.info(f"加载会话: {session_name}")
        response = requests.get(f"{API_BASE_URL}/conversations/{session_name}", timeout=10)
        if response.status_code == 200:
            data = response.json()
            logger.info(f"会话加载成功: {session_name}, 消息数: {len(data.get('messages', []))}")
            return data
        elif response.status_code == 404:
            logger.warning(f"会话不存在: {session_name}")
            return None
        else:
            logger.error(f"加载会话失败: {session_name}, status: {response.status_code}")
            return None
    except Exception as e:
        logger.error(f"加载会话异常: {session_name}, {e}")
        st.error(f"加载会话失败: {e}")
        return None

def delete_session(session_name):
    """从后端删除会话"""
    try:
        logger.info(f"删除会话: {session_name}")
        response = requests.delete(f"{API_BASE_URL}/conversations/{session_name}", timeout=10)
        if response.status_code == 200:
            logger.info(f"会话删除成功: {session_name}")
            return True
        else:
            logger.error(f"删除会话失败: {session_name}, status: {response.status_code}")
            return False
    except Exception as e:
        logger.error(f"删除会话异常: {session_name}, {e}")
        st.error(f"删除会话失败: {e}")
        return False