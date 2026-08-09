from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Note(Base):
    __tablename__ = "notes"
    
    id         = Column(Integer, primary_key=True)
    title      = Column(String(200), nullable=False)
    content    = Column(String(2000), nullable=False)
    category   = Column(String(50), nullable=False)
    is_pinned  = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())