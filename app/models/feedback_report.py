"""FeedbackReport — AI-generated personalized student feedback."""

from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class FeedbackReport(Base):
    __tablename__ = "feedback_reports"

    id                  = Column(Integer, primary_key=True, index=True, autoincrement=True)
    result_id           = Column(Integer, ForeignKey("results.id", ondelete="CASCADE"), nullable=False, unique=True)
    student_id          = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    exam_id             = Column(Integer, ForeignKey("exams.id", ondelete="RESTRICT"), nullable=False, index=True)
    overall_feedback    = Column(Text, nullable=True)
    strengths           = Column(Text, nullable=True)
    weak_areas          = Column(Text, nullable=True)
    recommendations     = Column(Text, nullable=True)
    topic_wise_analysis = Column(Text, nullable=True)
    study_plan          = Column(Text, nullable=True)
    model_used          = Column(String(100), nullable=True)
    generated_at        = Column(DateTime, nullable=False, default=datetime.utcnow)

    # Relationships
    result      = relationship("Result", back_populates="feedback_report")
    student     = relationship("User", back_populates="feedback_reports")
    exam        = relationship("Exam", back_populates="feedback_reports")

    def __repr__(self):
        return f"<FeedbackReport id={self.id} student={self.student_id} exam={self.exam_id}>"
