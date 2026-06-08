from collections.abc import AsyncGenerator
import uuid
from sqlalchemy import Column, String, Text, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import DeclarativeBase, relationship
from datetime import datetime,timezone
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession

DATABASE_URL = "sqlite+aiosqlitete:///./test.db"


class Post(DeclarativeBase):
    __tablename__ = "posts"
    id = Column(UUID(as_uuid = True), primary_key = True, default = uuid.uuid4)
    caption = Column(Text)
    url = Column(String, nullable = False)
    file_name = Column(String , nullable = False)
    file_type = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    
engine = create_async_engine(url = DATABASE_URL)
async_session_maker = async_sessionmaker(engine, expire_on_commit=False)