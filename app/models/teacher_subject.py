"""Teacher-Subject assignment (many-to-many) model."""

from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class TeacherSubject(Base):
    __tablename__ = "teacher_subjects"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    teacher_id  = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    subject_id  = Column(Integer, ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False)
    assigned_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("teacher_id", "subject_id", name="uq_teacher_subject"),
    )

    # Relationships
    teacher     = relationship("User", back_populates="teacher_subjects")
    subject     = relationship("Subject", back_populates="teacher_subjects")
