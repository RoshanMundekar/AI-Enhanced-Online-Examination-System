"""Answer model — student's answer to each question in an attempt."""

from sqlalchemy import Column, Integer, Boolean, Text, DateTime, Enum, DECIMAL, ForeignKey, UniqueConstraint
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class SelectedOption(str, enum.Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"


class Answer(Base):
    __tablename__ = "answers"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    attempt_id      = Column(Integer, ForeignKey("attempts.id", ondelete="CASCADE"), nullable=False, index=True)
    question_id     = Column(Integer, ForeignKey("question_bank.id", ondelete="RESTRICT"), nullable=False, index=True)
    # MCQ
    selected_option = Column(Enum(SelectedOption), nullable=True)
    # Subjective
    answer_text     = Column(Text, nullable=True)
    # Scoring
    marks_awarded   = Column(DECIMAL(5, 2), nullable=True)
    is_correct      = Column(Boolean, nullable=True)
    # AI Evaluation
    ai_score        = Column(DECIMAL(5, 2), nullable=True)
    ai_explanation  = Column(Text, nullable=True)
    ai_feedback     = Column(Text, nullable=True)
    # Timing
    answered_at     = Column(DateTime, nullable=False, default=datetime.utcnow)
    last_updated    = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    __table_args__ = (
        UniqueConstraint("attempt_id", "question_id", name="uq_answer"),
    )

    # Relationships
    attempt     = relationship("Attempt", back_populates="answers")
    question    = relationship("QuestionBank", back_populates="answers")

    def __repr__(self):
        return f"<Answer id={self.id} attempt_id={self.attempt_id} q_id={self.question_id}>"
