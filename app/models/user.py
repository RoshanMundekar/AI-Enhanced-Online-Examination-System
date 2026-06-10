"""User model — central auth table for Admin, Teacher, Student."""

from sqlalchemy import Column, Integer, String, Boolean, Enum, DateTime, Text
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime
import enum


class UserRole(str, enum.Enum):
    admin = "admin"
    teacher = "teacher"
    student = "student"


class User(Base):
    __tablename__ = "users"

    id              = Column(Integer, primary_key=True, index=True, autoincrement=True)
    full_name       = Column(String(150), nullable=False)
    email           = Column(String(255), nullable=False, unique=True, index=True)
    hashed_password = Column(String(255), nullable=False)
    role            = Column(Enum(UserRole), nullable=False, default=UserRole.student)
    is_active       = Column(Boolean, nullable=False, default=True)
    is_verified     = Column(Boolean, nullable=False, default=False)
    profile_image   = Column(String(500), nullable=True)
    phone           = Column(String(20), nullable=True)
    created_at      = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at      = Column(DateTime, nullable=False, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_login      = Column(DateTime, nullable=True)

    # Relationships
    teacher_profile     = relationship("TeacherProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    student_profile     = relationship("StudentProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    created_courses     = relationship("Course", foreign_keys="Course.created_by", back_populates="creator")
    created_subjects    = relationship("Subject", foreign_keys="Subject.created_by", back_populates="creator")
    created_questions   = relationship("QuestionBank", foreign_keys="QuestionBank.created_by", back_populates="creator")
    created_exams       = relationship("Exam", foreign_keys="Exam.created_by", back_populates="creator")
    teacher_subjects    = relationship("TeacherSubject", back_populates="teacher", cascade="all, delete-orphan")
    exam_enrollments    = relationship("ExamEnrollment", back_populates="student", cascade="all, delete-orphan")
    attempts            = relationship("Attempt", back_populates="student", cascade="all, delete-orphan")
    results             = relationship("Result", back_populates="student", cascade="all, delete-orphan")
    notifications       = relationship("Notification", back_populates="user", cascade="all, delete-orphan")
    activity_logs       = relationship("ActivityLog", back_populates="user")
    refresh_tokens      = relationship("RefreshToken", back_populates="user", cascade="all, delete-orphan")
    feedback_reports    = relationship("FeedbackReport", back_populates="student", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<User id={self.id} email={self.email} role={self.role}>"
