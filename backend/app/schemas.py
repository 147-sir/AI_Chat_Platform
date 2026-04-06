from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ConversationBase(BaseModel):
    session_name: str
    nick_name: Optional[str] = None
    nature: Optional[str] = None
    messages: Optional[List[dict]] = []

# 创建数据
class ConversationCreate(ConversationBase):
    pass

# 返回数据
class ConversationResponse(ConversationBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
