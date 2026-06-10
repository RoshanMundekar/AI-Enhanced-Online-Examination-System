"""Subject model."""

from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class Subject(Base):
    __tablename__ = "subjects"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name            = Column(String(200), nullable=False)
    code            = Column(String(20), nullable=False, unique=True, index=True)
    description     = Column(Text, nullable=True)
    course_id       = Column(Integer, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False, index=True)
    semester        = Column(Integer, nullable=False, default=1)
    credits         = Column(Integer, nullable=False, default=4)
    is_active       = Column(Boolean, nullable=False, default=True)
    created_by      = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    course          = relationship("Course", back_populates="subjects")
    creator         = relationship("User", foreign_keys=[created_by], back_populates="created_subjects")
    teacher_subjects = relationship("TeacherSubject", back_populates="subject", cascade="all, delete-orphan")
    questions       = relationship("QuestionBank", back_populates="subject", cascade="all, delete-orphan")
    exams           = relationship("Exam", back_populates="subject")

    def __repr__(self):
        return f"<Subject id={self.id} code={self.code} name={self.name}>"
