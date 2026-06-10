"""Notification model — in-app notifications."""

from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class NotificationType(str, enum.Enum):
    info    = "info"
    success = "success"
    warning = "warning"
    error   = "error"
    exam    = "exam"


class Notification(Base):
    __tablename__ = "notifications"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id     = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    title       = Column(String(300), nullable=False)
    message     = Column(Text, nullable=False)
    type        = Column(Enum(NotificationType), nullable=False, default=NotificationType.info)
    is_read     = Column(Boolean, nullable=False, default=False, index=True)
    link        = Column(String(500), nullable=True)
    created_at  = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    user        = relationship("User", back_populates="notifications")
