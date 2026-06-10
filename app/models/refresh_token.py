"""RefreshToken — JWT refresh token persistence."""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id     = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    token       = Column(String(500), nullable=False, unique=True, index=True)
    expires_at  = Column(DateTime, nullable=False)
    is_revoked  = Column(Boolean, nullable=False, default=False)
    created_at  = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    user        = relationship("User", back_populates="refresh_tokens")
