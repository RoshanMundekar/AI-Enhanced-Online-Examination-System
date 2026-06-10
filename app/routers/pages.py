"""
HTML Page Router — serves Jinja2-rendered HTML pages for browser navigation.
All UI pages are served from here.
"""

from fastapi import APIRouter, Depends, Request, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import desc, func
from typing import Optional
from datetime import datetime

from app.database import get_db
from app.models.user import User, UserRole
from app.models.exam import Exam, ExamStatus
from app.models.course import Course
from app.models.subject import Subject
from app.models.result import Result
from app.models.attempt import Attempt, AttemptStatus
from app.models.exam_enrollment import ExamEnrollment
from app.models.question_bank import QuestionBank
from app.models.activity_log import ActivityLog
from app.models.notification import Notification
from app.utils.dependencies import get_optional_user, get_current_active_user

templates = Jinja2Templates(directory="app/templates")
router = APIRouter(tags=["Pages"])


def get_unread_notifications(db: Session, user_id: int) -> int:
    return db.query(func.count(Notification.id)).filter(
        Notification.user_id == user_id,
        Notification.is_read == False,
    ).scalar() or 0


# ── Public Pages ─────────────────────────────────────────────────────────────

@router.get("/", response_class=HTMLResponse)
async def home(request: Request, user: Optional[User] = Depends(get_optional_user)):
    if user:
        return RedirectResponse(url=f"/{user.role.value}/dashboard")
    return templates.TemplateResponse("auth/login.html", {"request": request})


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request, user: Optional[User] = Depends(get_optional_user)):
    if user:
        return RedirectResponse(url=f"/{user.role.value}/dashboard")
    return templates.TemplateResponse("auth/login.html", {"request": request, "error": None})


@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request, user: Optional[User] = Depends(get_optional_user)):
    if user:
        return RedirectResponse(url=f"/{user.role.value}/dashboard")
    return templates.TemplateResponse("auth/register.html", {"request": request, "error": None})


@router.get("/logout")
async def logout_page(request: Request):
    response = RedirectResponse(url="/login")
    response.delete_cookie("access_token")
    response.delete_cookie("refresh_token")
    return response


# ── Admin Pages ──────────────────────────────────────────────────────────────

@router.get("/admin/dashboard", response_class=HTMLResponse)
async def admin_dashboard_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=403)
    notif_count = get_unread_notifications(db, current_user.id)
    return templates.TemplateResponse("admin/dashboard.html", {
        "request": request,
        "user": current_user,
        "notif_count": notif_count,
    })


@router.get("/admin/courses", response_class=HTMLResponse)
async def admin_courses_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=403)
    courses = db.query(Course).order_by(Course.name).all()
    return templates.TemplateResponse("admin/courses.html", {
        "request": request, "user": current_user, "courses": courses,
    })


@router.get("/admin/subjects", response_class=HTMLResponse)
async def admin_subjects_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=403)
    subjects = db.query(Subject).options(joinedload(Subject.course)).order_by(Subject.name).all()
    courses = db.query(Course).filter(Course.is_active == True).all()
    return templates.TemplateResponse("admin/subjects.html", {
        "request": request, "user": current_user,
        "subjects": subjects, "courses": courses,
    })


@router.get("/admin/users", response_class=HTMLResponse)
async def admin_users_page(
    request: Request,
    role: Optional[str] = None,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=403)
    query = db.query(User)
    if role:
        query = query.filter(User.role == role)
    users = query.order_by(desc(User.created_at)).all()
    return templates.TemplateResponse("admin/users.html", {
        "request": request, "user": current_user, "users": users, "filter_role": role,
    })


@router.get("/admin/activity-logs", response_class=HTMLResponse)
async def admin_logs_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.admin:
        raise HTTPException(status_code=403)
    logs = db.query(ActivityLog).order_by(desc(ActivityLog.created_at)).limit(100).all()
    return templates.TemplateResponse("admin/activity_logs.html", {
        "request": request, "user": current_user, "logs": logs,
    })


# ── Teacher Pages ────────────────────────────────────────────────────────────

@router.get("/teacher/dashboard", response_class=HTMLResponse)
async def teacher_dashboard_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    notif_count = get_unread_notifications(db, current_user.id)
    recent_exams = (
        db.query(Exam)
        .filter(Exam.created_by == current_user.id)
        .order_by(desc(Exam.created_at))
        .limit(5)
        .all()
    )
    return templates.TemplateResponse("teacher/dashboard.html", {
        "request": request, "user": current_user,
        "recent_exams": recent_exams, "notif_count": notif_count,
    })


@router.get("/teacher/exams", response_class=HTMLResponse)
async def teacher_exams_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    exams = (
        db.query(Exam)
        .options(joinedload(Exam.subject))
        .filter(Exam.created_by == current_user.id)
        .order_by(desc(Exam.created_at))
        .all()
    )
    return templates.TemplateResponse("teacher/exams.html", {
        "request": request, "user": current_user, "exams": exams,
    })


@router.get("/teacher/exams/create", response_class=HTMLResponse)
async def teacher_create_exam_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    subjects = db.query(Subject).filter(Subject.is_active == True).all()
    return templates.TemplateResponse("teacher/create_exam.html", {
        "request": request, "user": current_user, "subjects": subjects,
    })


@router.get("/teacher/questions", response_class=HTMLResponse)
async def teacher_questions_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    questions = (
        db.query(QuestionBank)
        .options(joinedload(QuestionBank.subject))
        .filter(QuestionBank.created_by == current_user.id, QuestionBank.is_active == True)
        .order_by(desc(QuestionBank.created_at))
        .limit(100)
        .all()
    )
    subjects = db.query(Subject).filter(Subject.is_active == True).all()
    return templates.TemplateResponse("teacher/questions.html", {
        "request": request, "user": current_user,
        "questions": questions, "subjects": subjects,
    })


@router.get("/teacher/exams/{exam_id}/manage", response_class=HTMLResponse)
async def teacher_manage_exam_page(
    exam_id: int,
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    exam = (
        db.query(Exam)
        .options(joinedload(Exam.subject))
        .filter(Exam.id == exam_id, Exam.created_by == current_user.id)
        .first()
    )
    if not exam:
        raise HTTPException(status_code=404)
    subjects = db.query(Subject).filter(Subject.is_active == True).all()
    return templates.TemplateResponse("teacher/exam_manage.html", {
        "request": request, "user": current_user, "exam": exam, "subjects": subjects,
    })


@router.get("/teacher/exams/{exam_id}/results", response_class=HTMLResponse)
async def teacher_exam_results_page(
    exam_id: int,
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role not in (UserRole.teacher, UserRole.admin):
        raise HTTPException(status_code=403)
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse("teacher/exam_results.html", {
        "request": request, "user": current_user, "exam": exam,
    })


# ── Student Pages ────────────────────────────────────────────────────────────

@router.get("/student/dashboard", response_class=HTMLResponse)
async def student_dashboard_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.student:
        raise HTTPException(status_code=403)
    notif_count = get_unread_notifications(db, current_user.id)
    return templates.TemplateResponse("student/dashboard.html", {
        "request": request, "user": current_user, "notif_count": notif_count,
    })


@router.get("/student/exams", response_class=HTMLResponse)
async def student_exams_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.student:
        raise HTTPException(status_code=403)
    return templates.TemplateResponse("student/exams.html", {
        "request": request, "user": current_user,
    })


@router.get("/student/exams/{exam_id}/attempt", response_class=HTMLResponse)
async def student_attempt_page(
    exam_id: int,
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.student:
        raise HTTPException(status_code=403)
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse("student/exam_attempt.html", {
        "request": request, "user": current_user, "exam": exam,
    })


@router.get("/student/results", response_class=HTMLResponse)
async def student_results_page(
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.student:
        raise HTTPException(status_code=403)
    return templates.TemplateResponse("student/results.html", {
        "request": request, "user": current_user,
    })


@router.get("/student/results/{result_id}", response_class=HTMLResponse)
async def student_result_detail_page(
    result_id: int,
    request: Request,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db),
):
    if current_user.role != UserRole.student:
        raise HTTPException(status_code=403)
    result = db.query(Result).filter(Result.id == result_id, Result.student_id == current_user.id).first()
    if not result:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse("student/result_detail.html", {
        "request": request, "user": current_user, "result": result,
    })
