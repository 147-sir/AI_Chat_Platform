from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..schemas import ConversationCreate, ConversationResponse
from ..crud import (
    get_conversations, get_conversation, create_conversation,
    update_conversation, delete_conversation
)

from ..logger import get_logger

router = APIRouter()
logger = get_logger(__name__)

# 获取所有的会话
@router.get("/", response_model=list[ConversationResponse])
async def list_conversations(db: AsyncSession = Depends(get_db)):
    logger.info("获取会话列表")
    return await get_conversations(db)

# 获取指定会话
@router.get("/{session_name}", response_model=ConversationResponse)
async def get_conversation_by_name(session_name: str, db: AsyncSession = Depends(get_db)):
    logger.info(f"获取会话: {session_name}")
    conv = await get_conversation(db, session_name)
    if not conv:
        raise HTTPException(
            status_code=404,
            detail="会话不存在"
        )
    return conv

# 创建会话
@router.post("/", response_model=ConversationResponse)
async def create_conversation_endpoint(conv: ConversationCreate, db: AsyncSession = Depends(get_db)):
    logger.info(f"创建会话: {conv.session_name}")
    return await create_conversation(db, conv)

# 更新会话
@router.put("/{session_name}", response_model=ConversationResponse)
async def update_conversation_endpoint(session_name: str, conv: ConversationCreate, db: AsyncSession = Depends(get_db)):
    logger.info(f"更新会话: {session_name}")
    result = await update_conversation(db, session_name, conv)
    if not result:
        raise HTTPException(
            status_code=404,
            detail="会话不存在"
        )
    return result

# 删除会话
@router.delete("/{session_name}")
async def delete_conversation_endpoint(session_name:str, db:AsyncSession = Depends(get_db)):
    logger.info(f"删除会话: {session_name}")
    success = await delete_conversation(db, session_name)
    if not success:
        raise HTTPException(
            status_code=404,
            detail="会话不存在"
        )
    return {"message": "删除成功"}

