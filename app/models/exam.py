"""Exam model — exam configuration and scheduling."""

from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, Enum, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class ExamStatus(str, enum.Enum):
    draft       = "draft"
    published   = "published"
    active      = "active"
    completed   = "completed"
    cancelled   = "cancelled"


class Exam(Base):
    __tablename__ = "exams"

    id                      = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title                   = Column(String(300), nullable=False)
    description             = Column(Text, nullable=True)
    subject_id              = Column(Integer, ForeignKey("subjects.id", ondelete="RESTRICT"), nullable=False, index=True)
    created_by              = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    # Timing
    start_datetime          = Column(DateTime, nullable=False)
    end_datetime            = Column(DateTime, nullable=False)
    duration_minutes        = Column(Integer, nullable=False, default=60)
    # Scoring
    total_marks             = Column(DECIMAL(7, 2), nullable=False, default=100.00)
    passing_marks           = Column(DECIMAL(7, 2), nullable=False, default=40.00)
    total_questions         = Column(Integer, nullable=False, default=0)
    mcq_count               = Column(Integer, nullable=False, default=0)
    subjective_count        = Column(Integer, nullable=False, default=0)
    # Rules
    negative_marking        = Column(Boolean, nullable=False, default=False)
    negative_marks_per_q    = Column(DECIMAL(4, 2), nullable=False, default=0.25)
    shuffle_questions       = Column(Boolean, nullable=False, default=True)
    shuffle_options         = Column(Boolean, nullable=False, default=True)
    allow_review            = Column(Boolean, nullable=False, default=True)
    # Proctoring
    tab_switch_limit        = Column(Integer, nullable=False, default=3)
    fullscreen_required     = Column(Boolean, nullable=False, default=True)
    webcam_required         = Column(Boolean, nullable=False, default=False)
    # Status & Meta
    status                  = Column(Enum(ExamStatus), nullable=False, default=ExamStatus.draft, index=True)
    instructions            = Column(Text, nullable=True)
    created_at              = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at              = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    subject                 = relationship("Subject", back_populates="exams")
    creator                 = relationship("User", foreign_keys=[created_by], back_populates="created_exams")
    exam_questions          = relationship("ExamQuestion", back_populates="exam", cascade="all, delete-orphan", order_by="ExamQuestion.order_number")
    enrollments             = relationship("ExamEnrollment", back_populates="exam", cascade="all, delete-orphan")
    attempts                = relationship("Attempt", back_populates="exam")
    results                 = relationship("Result", back_populates="exam")
    feedback_reports        = relationship("FeedbackReport", back_populates="exam")

    def __repr__(self):
        return f"<Exam id={self.id} title={self.title} status={self.status}>"
