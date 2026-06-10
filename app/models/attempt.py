"""Attempt model — tracks each student's exam session."""

from sqlalchemy import Column, Integer, Boolean, DateTime, Enum, DECIMAL, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class AttemptStatus(str, enum.Enum):
    in_progress     = "in_progress"
    submitted       = "submitted"
    auto_submitted  = "auto_submitted"
    terminated      = "terminated"


class Attempt(Base):
    __tablename__ = "attempts"

    id                      = Column(Integer, primary_key=True, index=True, autoincrement=True)
    exam_id                 = Column(Integer, ForeignKey("exams.id", ondelete="RESTRICT"), nullable=False, index=True)
    student_id              = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    # Timing
    started_at              = Column(DateTime, nullable=False, default=datetime.utcnow)
    submitted_at            = Column(DateTime, nullable=True)
    time_taken_seconds      = Column(Integer, nullable=True)
    # Status
    status                  = Column(Enum(AttemptStatus), nullable=False, default=AttemptStatus.in_progress, index=True)
    # Proctoring
    tab_switch_count        = Column(Integer, nullable=False, default=0)
    fullscreen_exits        = Column(Integer, nullable=False, default=0)
    suspicious_activity     = Column(Boolean, nullable=False, default=False)
    # Scores (filled after evaluation)
    total_marks             = Column(DECIMAL(7, 2), nullable=True)
    obtained_marks          = Column(DECIMAL(7, 2), nullable=True)
    percentage              = Column(DECIMAL(5, 2), nullable=True)
    is_passed               = Column(Boolean, nullable=True)
    # AI evaluation tracking
    ai_evaluated            = Column(Boolean, nullable=False, default=False)
    evaluation_completed_at = Column(DateTime, nullable=True)
    created_at              = Column(DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("exam_id", "student_id", name="uq_attempt"),
    )

    # Relationships
    exam        = relationship("Exam", back_populates="attempts")
    student     = relationship("User", back_populates="attempts")
    answers     = relationship("Answer", back_populates="attempt", cascade="all, delete-orphan")
    result      = relationship("Result", back_populates="attempt", uselist=False, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Attempt id={self.id} exam_id={self.exam_id} student_id={self.student_id} status={self.status}>"
