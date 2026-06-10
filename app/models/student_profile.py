"""Student extended profile model."""

from sqlalchemy import Column, Integer, String, Date, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id         = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    roll_number     = Column(String(50), nullable=False, unique=True, index=True)
    course_id       = Column(Integer, ForeignKey("courses.id", ondelete="RESTRICT"), nullable=False, index=True)
    semester        = Column(Integer, nullable=False, default=1)
    batch_year      = Column(Integer, nullable=False)
    date_of_birth   = Column(Date, nullable=True)
    address         = Column(Text, nullable=True)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    user            = relationship("User", back_populates="student_profile")
    course          = relationship("Course", back_populates="student_profiles")

    def __repr__(self):
        return f"<StudentProfile user_id={self.user_id} roll={self.roll_number}>"
