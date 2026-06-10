"""ExamQuestion — bridge between Exam and QuestionBank."""

from sqlalchemy import Column, Integer, DECIMAL, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base


class ExamQuestion(Base):
    __tablename__ = "exam_questions"

    id          = Column(Integer, primary_key=True, index=True, autoincrement=True)
    exam_id     = Column(Integer, ForeignKey("exams.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id = Column(Integer, ForeignKey("question_bank.id", ondelete="RESTRICT"), nullable=False)
    order_number = Column(Integer, nullable=False, default=1)
    marks       = Column(DECIMAL(5, 2), nullable=False, default=1.00)

    __table_args__ = (
        UniqueConstraint("exam_id", "question_id", name="uq_exam_question"),
    )

    # Relationships
    exam        = relationship("Exam", back_populates="exam_questions")
    question    = relationship("QuestionBank", back_populates="exam_questions")
