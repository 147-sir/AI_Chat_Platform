from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, TEXT, JSON, DateTime,func
from datetime import datetime


class Base(DeclarativeBase):
    created_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), default=func.now, comment="创建时间")
    updated_at: Mapped[datetime] = mapped_column(DateTime, insert_default=func.now(), default=func.now, onupdate=func.now(), comment="更新时间")

class Conversation(Base):
    __tablename__="conversations"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True, comment="主键ID")
    session_name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, comment="会话名称")
    nick_name: Mapped[str] = mapped_column(String(50), comment="昵称")
    nature:Mapped[str] = mapped_column(TEXT, comment="性格")
    messages: Mapped[dict] = mapped_column(JSON, comment="消息")