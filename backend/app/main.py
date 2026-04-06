from fastapi import FastAPI
from .routers import conversations
from .database import init_db
from .logger import get_logger
from contextlib import asynccontextmanager

logger = get_logger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # 启动时
    logger.info("=" * 50)
    logger.info("FastAPI 后端启动")
    logger.info("=" * 50)
    await init_db()
    yield
    # 关闭时
    logger.info("FastAPI 后端关闭")

app = FastAPI(title="AI伴侣 API", version="1.0.0", lifespan=lifespan)

# 注册路由
app.include_router(conversations.router, prefix="/api/conversations", tags=["会话管理"])

@app.get("/")
async def root():
    return {"message": "AI伴侣 API 运行中", "version": "1.0.0"}
