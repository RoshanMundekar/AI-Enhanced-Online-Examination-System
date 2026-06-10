"""Question Bank model — stores all questions (MCQ, subjective, true/false)."""

from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, Enum, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class QuestionType(str, enum.Enum):
    mcq         = "mcq"
    subjective  = "subjective"
    true_false  = "true_false"


class Difficulty(str, enum.Enum):
    easy    = "easy"
    medium  = "medium"
    hard    = "hard"


class CorrectOption(str, enum.Enum):
    A = "A"
    B = "B"
    C = "C"
    D = "D"


class QuestionBank(Base):
    __tablename__ = "question_bank"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    subject_id      = Column(Integer, ForeignKey("subjects.id", ondelete="CASCADE"), nullable=False, index=True)
    created_by      = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    question_text   = Column(Text, nullable=False)
    question_type   = Column(Enum(QuestionType), nullable=False, default=QuestionType.mcq, index=True)
    difficulty      = Column(Enum(Difficulty), nullable=False, default=Difficulty.medium, index=True)
    marks           = Column(DECIMAL(5, 2), nullable=False, default=1.00)
    # MCQ fields
    option_a        = Column(Text, nullable=True)
    option_b        = Column(Text, nullable=True)
    option_c        = Column(Text, nullable=True)
    option_d        = Column(Text, nullable=True)
    correct_option  = Column(Enum(CorrectOption), nullable=True)
    # Subjective fields
    model_answer    = Column(Text, nullable=True)
    keywords        = Column(Text, nullable=True)
    # Metadata
    topic           = Column(String(200), nullable=True)
    is_ai_generated = Column(Boolean, nullable=False, default=False)
    is_active       = Column(Boolean, nullable=False, default=True)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    subject         = relationship("Subject", back_populates="questions")
    creator         = relationship("User", foreign_keys=[created_by], back_populates="created_questions")
    exam_questions  = relationship("ExamQuestion", back_populates="question", cascade="all, delete-orphan")
    answers         = relationship("Answer", back_populates="question")

    def __repr__(self):
        return f"<Question id={self.id} type={self.question_type} difficulty={self.difficulty}>"
