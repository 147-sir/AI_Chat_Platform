from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from .schemas import ConversationCreate
from .models import Conversation
from .logger import get_logger

logger = get_logger(__name__)

# 获取所有会话
async def get_conversations(db: AsyncSession):
    result = await db.execute(select(Conversation).order_by(Conversation.created_at.desc()))
    return result.scalars().all()
# 获取单个会话
async def get_conversation(db: AsyncSession, session_name: str):
    result = await db.execute(select(Conversation).where(Conversation.session_name == session_name))
    return result.scalar_one_or_none()
# 创建会话
async def create_conversation(db: AsyncSession, conv: ConversationCreate):
    # 把前端传来的数据变成字典，拆开放进数据库模型中
    db_conv = Conversation(**conv.model_dump())
    db.add(db_conv)
    await db.commit()
    # 从数据库重新读取
    await db.refresh(db_conv)
    # 打印日志
    logger.info(f"创建会话: {conv.session_name}")
    return db_conv
# 更新会话
async def update_conversation(db: AsyncSession, session_name: str, conv: ConversationCreate):
    db_conv = await get_conversation(db, session_name)
    if db_conv:
        db_conv.session_name = conv.session_name
        db_conv.nick_name = conv.nick_name
        db_conv.nature = conv.nature
        db_conv.messages = conv.messages
        await db.commit()
        await db.refresh(db_conv)
        logger.info(f"更新会话: {session_name}")
    return db_conv
# 删除会话
async def delete_conversation(db: AsyncSession, session_name: str):
    result = await db.execute(delete(Conversation).where(Conversation.session_name == session_name))
    await db.commit()
    success = result.rowcount > 0
    if success:
        logger.info(f"删除会话: {session_name}")
    return success
