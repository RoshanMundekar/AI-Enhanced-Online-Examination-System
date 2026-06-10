"""Teacher extended profile model."""

from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class TeacherProfile(Base):
    __tablename__ = "teacher_profiles"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id         = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    employee_id     = Column(String(50), nullable=False, unique=True)
    department      = Column(String(150), nullable=True)
    qualification   = Column(String(200), nullable=True)
    specialization  = Column(String(200), nullable=True)
    joining_date    = Column(Date, nullable=True)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user            = relationship("User", back_populates="teacher_profile")

    def __repr__(self):
        return f"<TeacherProfile user_id={self.user_id} emp_id={self.employee_id}>"
