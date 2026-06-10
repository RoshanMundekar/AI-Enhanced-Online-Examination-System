"""ActivityLog — system-wide audit trail."""

from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class LogStatus(str, enum.Enum):
    success = "success"
    failure = "failure"
    warning = "warning"


class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id     = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    action      = Column(String(100), nullable=False, index=True)
    entity_type = Column(String(50), nullable=True)
    entity_id   = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
    ip_address  = Column(String(45), nullable=True)
    user_agent  = Column(String(500), nullable=True)
    status      = Column(Enum(LogStatus), nullable=False, default=LogStatus.success)
    created_at  = Column(DateTime, nullable=False, default=datetime.utcnow, index=True)

    # Relationships
    user        = relationship("User", back_populates="activity_logs")

    def __repr__(self):
        return f"<ActivityLog id={self.id} action={self.action} user={self.user_id}>"
