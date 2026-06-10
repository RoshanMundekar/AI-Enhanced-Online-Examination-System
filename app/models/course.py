"""Course model."""

from sqlalchemy import Column, Integer, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class Course(Base):
    __tablename__ = "courses"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name            = Column(String(200), nullable=False)
    code            = Column(String(20), nullable=False, unique=True, index=True)
    description     = Column(Text, nullable=True)
    duration_years  = Column(Integer, nullable=False, default=2)
    is_active       = Column(Boolean, nullable=False, default=True)
    created_by      = Column(Integer, ForeignKey("users.id", ondelete="RESTRICT"), nullable=False)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    creator         = relationship("User", foreign_keys=[created_by], back_populates="created_courses")
    subjects        = relationship("Subject", back_populates="course", cascade="all, delete-orphan")
    student_profiles = relationship("StudentProfile", back_populates="course")

    def __repr__(self):
        return f"<Course id={self.id} code={self.code} name={self.name}>"
