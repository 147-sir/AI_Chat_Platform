# AI 智能伴侣

## 项目介绍
本项目采用 FastAPI 构建高性能异步 API，结合 Streamlit 快速搭建 AI 交互界面，实现前后端分离。

## 技术栈
- Python
- Streamlit（前端界面）
- FastAPI（后端API）
- MySQL（数据存储）
- SQLAlchemy（ORM）
- DeepSeek API（AI对话）

## 功能
- 多会话管理（创建/保存/加载/删除）
- 个性化性格定制
- 流式对话输出
- RESTful API接口
- 日志记录


## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```
### 2. 配置环境变量
创建 `.env` 文件，内容如下：
```env
DATABASE_URL=mysql+aiomysql://root:你的密码@localhost:3306/ai_chat?charset=utf8
DEEPSEEK_API_KEY=你的DeepSeek API密钥
```

### 3. 创建数据库
```sql
CREATE DATABASE ai_chat;
```

### 4. 初始化数据表
```bash
cd backend
python -c "import asyncio; from app.database import init_db; asyncio.run(init_db())"
cd ..
```

### 5. 启动后端
```bash
cd backend
uvicorn app.main:app --reload
```
### 6. 启动前端
```bash
cd frontend
streamlit run app/main.py
```