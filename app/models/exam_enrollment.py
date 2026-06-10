"""ExamEnrollment — which students can attempt which exams."""

from sqlalchemy import Column, Integer, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class ExamEnrollment(Base):
    __tablename__ = "exam_enrollments"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    exam_id     = Column(Integer, ForeignKey("exams.id", ondelete="CASCADE"), nullable=False)
    student_id  = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    enrolled_at = Column(DateTime, nullable=False, default=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("exam_id", "student_id", name="uq_enrollment"),
    )

    # Relationships
    exam        = relationship("Exam", back_populates="enrollments")
    student     = relationship("User", back_populates="exam_enrollments")
