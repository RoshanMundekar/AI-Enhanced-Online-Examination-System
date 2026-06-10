"""Result model — final computed scores for an attempt."""

from sqlalchemy import Column, Integer, Boolean, String, DateTime, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class Result(Base):
    __tablename__ = "results"

    id                  = Column(Integer, primary_key=True, index=True, autoincrement=True)
    attempt_id          = Column(Integer, ForeignKey("attempts.id", ondelete="CASCADE"), nullable=False, unique=True)
    student_id          = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    exam_id             = Column(Integer, ForeignKey("exams.id", ondelete="RESTRICT"), nullable=False, index=True)
    # Scores
    total_marks         = Column(DECIMAL(7, 2), nullable=False)
    obtained_marks      = Column(DECIMAL(7, 2), nullable=False)
    mcq_marks           = Column(DECIMAL(7, 2), nullable=False, default=0.00)
    subjective_marks    = Column(DECIMAL(7, 2), nullable=False, default=0.00)
    negative_marks      = Column(DECIMAL(7, 2), nullable=False, default=0.00)
    percentage          = Column(DECIMAL(5, 2), nullable=False)
    grade               = Column(String(5), nullable=True)
    rank_in_exam        = Column(Integer, nullable=True)
    is_passed           = Column(Boolean, nullable=False, default=False)
    # Statistics
    correct_answers     = Column(Integer, nullable=False, default=0)
    wrong_answers       = Column(Integer, nullable=False, default=0)
    unattempted         = Column(Integer, nullable=False, default=0)
    time_taken_seconds  = Column(Integer, nullable=True)
    # Flags
    ai_report_generated = Column(Boolean, nullable=False, default=False)
    published           = Column(Boolean, nullable=False, default=False)
    created_at          = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    attempt         = relationship("Attempt", back_populates="result")
    student         = relationship("User", back_populates="results")
    exam            = relationship("Exam", back_populates="results")
    feedback_report = relationship("FeedbackReport", back_populates="result", uselist=False, cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Result id={self.id} student={self.student_id} exam={self.exam_id} pct={self.percentage}>"
