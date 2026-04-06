from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from .models import Base
from .logger import get_logger
import os

logger = get_logger(__name__)

# 从环境变量读取
DATABASE_URL = os.getenv('DATABASE_URL', 'mysql+aiomysql://root:123456@localhost:3306/ai_chat?charset=utf8')

engine = create_async_engine(DATABASE_URL, echo=False, pool_size=10)
# 会话工厂
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

# 获取数据库会话
async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()

# 初始化数据库表
async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("数据库表创建完成")
