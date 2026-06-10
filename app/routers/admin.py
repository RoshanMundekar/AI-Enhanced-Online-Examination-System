"""
Admin Router — dashboard, user management, course/subject management.
All endpoints require Admin role.
"""

from fastapi import APIRouter, Depends, HTTPException, Request, status, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, desc
from typing import Optional, List

from app.database import get_db
from app.models.user import User, UserRole
from app.models.course import Course
from app.models.subject import Subject
from app.models.exam import Exam, ExamStatus
from app.models.attempt import Attempt, AttemptStatus
from app.models.result import Result
from app.models.activity_log import ActivityLog
from app.models.teacher_profile import TeacherProfile
from app.models.student_profile import StudentProfile
from app.schemas.course import CourseCreate, CourseUpdate, CourseResponse, SubjectCreate, SubjectUpdate, SubjectResponse
from app.schemas.auth import UserRegister, UserResponse
from app.utils.dependencies import require_admin
from app.utils.security import hash_password
from app.services.auth_service import register_user
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/admin", tags=["Admin"])


# ── Dashboard Stats ──────────────────────────────────────────────────────────

@router.get("/dashboard/stats")
async def get_dashboard_stats(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    """Admin dashboard statistics."""
    total_students  = db.query(func.count(User.id)).filter(User.role == UserRole.student, User.is_active == True).scalar() or 0
    total_teachers  = db.query(func.count(User.id)).filter(User.role == UserRole.teacher, User.is_active == True).scalar() or 0
    total_exams     = db.query(func.count(Exam.id)).scalar() or 0
    active_exams    = db.query(func.count(Exam.id)).filter(Exam.status.in_([ExamStatus.active, ExamStatus.published])).scalar() or 0
    total_courses   = db.query(func.count(Course.id)).filter(Course.is_active == True).scalar() or 0
    total_subjects  = db.query(func.count(Subject.id)).filter(Subject.is_active == True).scalar() or 0
    total_attempts  = db.query(func.count(Attempt.id)).filter(Attempt.status.in_([AttemptStatus.submitted, AttemptStatus.auto_submitted])).scalar() or 0
    avg_score       = db.query(func.avg(Result.percentage)).scalar() or 0.0

    recent_logs = (
        db.query(ActivityLog)
        .order_by(desc(ActivityLog.created_at))
        .limit(10)
        .all()
    )

    return {
        "total_students": total_students,
        "total_teachers": total_teachers,
        "total_exams": total_exams,
        "active_exams": active_exams,
        "total_courses": total_courses,
        "total_subjects": total_subjects,
        "total_attempts": total_attempts,
        "average_score": round(float(avg_score), 2),
        "recent_activity": [
            {
                "id": log.id,
                "action": log.action,
                "description": log.description,
                "status": log.status,
                "created_at": log.created_at.isoformat(),
            }
            for log in recent_logs
        ],
    }


# ── Course Management ────────────────────────────────────────────────────────

@router.get("/courses", response_model=List[CourseResponse])
async def list_courses(
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    return db.query(Course).offset(skip).limit(limit).all()


@router.post("/courses", response_model=CourseResponse, status_code=201)
async def create_course(
    data: CourseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    existing = db.query(Course).filter(Course.code == data.code.upper()).first()
    if existing:
        raise HTTPException(status_code=409, detail=f"Course code '{data.code}' already exists.")
    course = Course(
        name=data.name,
        code=data.code.upper(),
        description=data.description,
        duration_years=data.duration_years,
        created_by=current_user.id,
    )
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


@router.put("/courses/{course_id}", response_model=CourseResponse)
async def update_course(
    course_id: int,
    data: CourseUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found.")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(course, field, value)
    db.commit()
    db.refresh(course)
    return course


@router.delete("/courses/{course_id}", status_code=204)
async def delete_course(
    course_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found.")
    db.delete(course)
    db.commit()


# ── Subject Management ───────────────────────────────────────────────────────

@router.get("/subjects", response_model=List[SubjectResponse])
async def list_subjects(
    course_id: Optional[int] = None,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    query = db.query(Subject)
    if course_id:
        query = query.filter(Subject.course_id == course_id)
    return query.all()


@router.post("/subjects", response_model=SubjectResponse, status_code=201)
async def create_subject(
    data: SubjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin),
):
    course = db.query(Course).filter(Course.id == data.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found.")
    existing = db.query(Subject).filter(Subject.code == data.code.upper()).first()
    if existing:
        raise HTTPException(status_code=409, detail=f"Subject code '{data.code}' already exists.")
    subject = Subject(
        name=data.name,
        code=data.code.upper(),
        description=data.description,
        course_id=data.course_id,
        semester=data.semester,
        credits=data.credits,
        created_by=current_user.id,
    )
    db.add(subject)
    db.commit()
    db.refresh(subject)
    return subject


@router.put("/subjects/{subject_id}", response_model=SubjectResponse)
async def update_subject(
    subject_id: int,
    data: SubjectUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    subject = db.query(Subject).filter(Subject.id == subject_id).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found.")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(subject, field, value)
    db.commit()
    db.refresh(subject)
    return subject


# ── User Management ──────────────────────────────────────────────────────────

@router.get("/users")
async def list_users(
    role: Optional[str] = None,
    is_active: Optional[bool] = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    query = db.query(User)
    if role:
        query = query.filter(User.role == role)
    if is_active is not None:
        query = query.filter(User.is_active == is_active)
    users = query.offset(skip).limit(limit).all()
    return [
        {
            "id": u.id,
            "full_name": u.full_name,
            "email": u.email,
            "role": u.role,
            "is_active": u.is_active,
            "is_verified": u.is_verified,
            "created_at": u.created_at.isoformat(),
            "last_login": u.last_login.isoformat() if u.last_login else None,
        }
        for u in users
    ]


@router.post("/users/create", response_model=UserResponse, status_code=201)
async def admin_create_user(
    data: UserRegister,
    request: Request,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    """Admin creates any user type (bypasses email verification)."""
    user = register_user(db, data, request)
    user.is_verified = True
    db.commit()
    return user


@router.patch("/users/{user_id}/toggle-status")
async def toggle_user_status(
    user_id: int,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    user.is_active = not user.is_active
    db.commit()
    return {"id": user_id, "is_active": user.is_active, "message": f"User {'activated' if user.is_active else 'deactivated'}."}


@router.get("/test-groq")
async def test_groq_connection(_: User = Depends(require_admin)):
    """Admin diagnostic: verify Groq API key and model are working."""
    from app.ai_engine.groq_client import test_connection
    result = test_connection()
    if result["ok"]:
        return result
    from fastapi import HTTPException
    raise HTTPException(status_code=503, detail=result)


@router.get("/activity-logs")
async def get_activity_logs(
    skip: int = 0,
    limit: int = 50,
    action: Optional[str] = None,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    query = db.query(ActivityLog).order_by(desc(ActivityLog.created_at))
    if action:
        query = query.filter(ActivityLog.action == action)
    logs = query.offset(skip).limit(limit).all()
    return [
        {
            "id": log.id,
            "user_id": log.user_id,
            "action": log.action,
            "entity_type": log.entity_type,
            "description": log.description,
            "ip_address": log.ip_address,
            "status": log.status,
            "created_at": log.created_at.isoformat(),
        }
        for log in logs
    ]
