"""
Student Router — exam listing, attempt, auto-save, submit, results, feedback.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, desc, and_
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel

from app.database import get_db
from app.models.user import User
from app.models.exam import Exam, ExamStatus
from app.models.attempt import Attempt, AttemptStatus
from app.models.answer import Answer
from app.models.result import Result
from app.models.feedback_report import FeedbackReport
from app.models.exam_enrollment import ExamEnrollment
from app.models.student_profile import StudentProfile
from app.services.exam_service import (
    start_exam_attempt, save_answer, submit_exam, record_tab_switch
)
from app.ai_engine.answer_evaluator import generate_personalized_feedback
from app.utils.dependencies import require_student
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/student", tags=["Student"])


# ── Student Dashboard ────────────────────────────────────────────────────────

@router.get("/dashboard")
async def student_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    profile = db.query(StudentProfile).filter(StudentProfile.user_id == current_user.id).first()
    enrolled_exams = db.query(ExamEnrollment).filter(ExamEnrollment.student_id == current_user.id).count()
    completed = db.query(Attempt).filter(
        Attempt.student_id == current_user.id,
        Attempt.status.in_([AttemptStatus.submitted, AttemptStatus.auto_submitted]),
    ).count()
    results = db.query(Result).filter(Result.student_id == current_user.id).all()
    avg_pct = sum(float(r.percentage) for r in results) / len(results) if results else 0
    pass_count = sum(1 for r in results if r.is_passed)

    upcoming = (
        db.query(Exam)
        .join(ExamEnrollment, and_(ExamEnrollment.exam_id == Exam.id, ExamEnrollment.student_id == current_user.id))
        .filter(Exam.start_datetime > datetime.now())
        .order_by(Exam.start_datetime)
        .limit(5)
        .all()
    )

    return {
        "student": {"name": current_user.full_name, "email": current_user.email},
        "profile": {"roll_number": profile.roll_number if profile else None},
        "stats": {
            "enrolled_exams": enrolled_exams,
            "completed_exams": completed,
            "average_percentage": round(avg_pct, 2),
            "passed": pass_count,
            "failed": completed - pass_count,
        },
        "upcoming_exams": [
            {
                "id": e.id,
                "title": e.title,
                "start_datetime": e.start_datetime.isoformat(),
                "duration_minutes": e.duration_minutes,
            }
            for e in upcoming
        ],
    }


# ── Available Exams ──────────────────────────────────────────────────────────

@router.get("/exams/available")
async def available_exams(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """List all exams the student is enrolled in."""
    enrollments = (
        db.query(ExamEnrollment)
        .options(joinedload(ExamEnrollment.exam))
        .filter(ExamEnrollment.student_id == current_user.id)
        .all()
    )

    # start/end_datetime are stored as local time — compare with local now.
    now = datetime.now()
    result = []
    for e in enrollments:
        exam = e.exam
        attempt = db.query(Attempt).filter(
            Attempt.exam_id == exam.id,
            Attempt.student_id == current_user.id,
        ).first()

        # Determine availability
        can_start = (
            exam.status in (ExamStatus.published, ExamStatus.active)
            and exam.start_datetime <= now <= exam.end_datetime
            and (attempt is None or attempt.status == AttemptStatus.in_progress)
        )

        result.append({
            "exam_id": exam.id,
            "title": exam.title,
            "subject_id": exam.subject_id,
            "start_datetime": exam.start_datetime.isoformat(),
            "end_datetime": exam.end_datetime.isoformat(),
            "duration_minutes": exam.duration_minutes,
            "total_marks": float(exam.total_marks),
            "status": exam.status,
            "attempt_status": attempt.status if attempt else None,
            "can_start": can_start,
            "instructions": exam.instructions,
        })

    return result


# ── Browse All Published Exams ───────────────────────────────────────────────

@router.get("/exams/browse")
async def browse_exams(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """All published/active exams visible to the student, with enrollment status."""
    from app.models.subject import Subject

    exams = (
        db.query(Exam)
        .options(joinedload(Exam.subject))
        .filter(Exam.status.in_([ExamStatus.published, ExamStatus.active]))
        .order_by(Exam.start_datetime)
        .all()
    )

    enrolled_ids = {
        e.exam_id for e in db.query(ExamEnrollment.exam_id)
        .filter(ExamEnrollment.student_id == current_user.id).all()
    }

    result = []
    for exam in exams:
        result.append({
            "exam_id": exam.id,
            "title": exam.title,
            "subject": exam.subject.name if exam.subject else "—",
            "start_datetime": exam.start_datetime.isoformat(),
            "end_datetime": exam.end_datetime.isoformat(),
            "duration_minutes": exam.duration_minutes,
            "total_marks": float(exam.total_marks),
            "total_questions": exam.total_questions,
            "status": exam.status.value,
            "is_enrolled": exam.id in enrolled_ids,
            "instructions": exam.instructions,
        })
    return result


@router.post("/exams/{exam_id}/enroll", status_code=201)
async def self_enroll(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Student self-enrolls in a published exam."""
    exam = db.query(Exam).filter(
        Exam.id == exam_id,
        Exam.status.in_([ExamStatus.published, ExamStatus.active]),
    ).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found or not available for enrollment.")

    existing = db.query(ExamEnrollment).filter(
        ExamEnrollment.exam_id == exam_id,
        ExamEnrollment.student_id == current_user.id,
    ).first()
    if existing:
        raise HTTPException(status_code=409, detail="Already enrolled in this exam.")

    db.add(ExamEnrollment(exam_id=exam_id, student_id=current_user.id))
    db.commit()
    return {"message": "Enrolled successfully.", "exam_id": exam_id}


# ── Start / Resume Exam ──────────────────────────────────────────────────────

@router.post("/exams/{exam_id}/start")
async def start_exam(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Start or resume an exam attempt."""
    data = start_exam_attempt(db, exam_id, current_user.id)
    return {
        "attempt_id": data["attempt_id"],
        "exam": {
            "id": data["exam"].id,
            "title": data["exam"].title,
            "duration_minutes": data["exam"].duration_minutes,
            "total_marks": float(data["exam"].total_marks),
            "negative_marking": data["exam"].negative_marking,
            "allow_review": data["exam"].allow_review,
            "tab_switch_limit": data["exam"].tab_switch_limit,
            "fullscreen_required": data["exam"].fullscreen_required,
            "instructions": data["exam"].instructions,
        },
        "questions": data["questions"],
        "remaining_seconds": data["remaining_seconds"],
        "tab_switch_count": data["tab_switch_count"],
    }


# ── Auto-Save Answer ─────────────────────────────────────────────────────────

class SaveAnswerRequest(BaseModel):
    question_id: int
    selected_option: Optional[str] = None
    answer_text: Optional[str] = None


@router.post("/attempts/{attempt_id}/save-answer")
async def auto_save_answer(
    attempt_id: int,
    data: SaveAnswerRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Auto-save a student's answer. Called every 30 seconds and on answer change."""
    answer = save_answer(
        db, attempt_id, data.question_id, current_user.id,
        data.selected_option, data.answer_text,
    )
    return {"saved": answer is not None, "question_id": data.question_id}


# ── Tab Switch Event ─────────────────────────────────────────────────────────

@router.post("/attempts/{attempt_id}/tab-switch")
async def tab_switched(
    attempt_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Record a tab switch event. May auto-terminate if limit exceeded."""
    result = record_tab_switch(db, attempt_id, current_user.id)
    return result


# ── Submit Exam ──────────────────────────────────────────────────────────────

class SubmitRequest(BaseModel):
    auto: bool = False


@router.post("/attempts/{attempt_id}/submit")
async def submit_exam_attempt(
    attempt_id: int,
    data: SubmitRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Submit exam. Returns result immediately with MCQ scores."""
    result = submit_exam(db, attempt_id, current_user.id, data.auto)
    return {
        "result_id": result.id,
        "obtained_marks": float(result.obtained_marks),
        "total_marks": float(result.total_marks),
        "percentage": float(result.percentage),
        "grade": result.grade,
        "is_passed": result.is_passed,
        "correct_answers": result.correct_answers,
        "wrong_answers": result.wrong_answers,
        "unattempted": result.unattempted,
        "message": "Exam submitted successfully!",
    }


# ── View Results ─────────────────────────────────────────────────────────────

@router.get("/results")
async def my_results(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    results = (
        db.query(Result)
        .options(joinedload(Result.exam))
        .filter(Result.student_id == current_user.id, Result.published == True)
        .order_by(desc(Result.created_at))
        .all()
    )
    return [
        {
            "result_id": r.id,
            "exam_id": r.exam_id,
            "exam_title": r.exam.title,
            "obtained_marks": float(r.obtained_marks),
            "total_marks": float(r.total_marks),
            "percentage": float(r.percentage),
            "grade": r.grade,
            "is_passed": r.is_passed,
            "correct_answers": r.correct_answers,
            "wrong_answers": r.wrong_answers,
            "unattempted": r.unattempted,
            "ai_report_generated": r.ai_report_generated,
            "created_at": r.created_at.isoformat(),
        }
        for r in results
    ]


@router.get("/results/{result_id}")
async def get_result_detail(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    result = (
        db.query(Result)
        .options(joinedload(Result.exam), joinedload(Result.feedback_report))
        .filter(Result.id == result_id, Result.student_id == current_user.id, Result.published == True)
        .first()
    )
    if not result:
        raise HTTPException(status_code=404, detail="Result not found.")

    feedback = result.feedback_report
    return {
        "result_id": result.id,
        "exam_title": result.exam.title,
        "obtained_marks": float(result.obtained_marks),
        "total_marks": float(result.total_marks),
        "mcq_marks": float(result.mcq_marks),
        "subjective_marks": float(result.subjective_marks),
        "negative_marks": float(result.negative_marks),
        "percentage": float(result.percentage),
        "grade": result.grade,
        "rank": result.rank_in_exam,
        "is_passed": result.is_passed,
        "correct_answers": result.correct_answers,
        "wrong_answers": result.wrong_answers,
        "unattempted": result.unattempted,
        "feedback": {
            "overall_feedback": feedback.overall_feedback if feedback else None,
            "strengths": feedback.strengths if feedback else None,
            "weak_areas": feedback.weak_areas if feedback else None,
            "recommendations": feedback.recommendations if feedback else None,
            "study_plan": feedback.study_plan if feedback else None,
        } if feedback else None,
    }


@router.post("/results/{result_id}/generate-feedback")
async def generate_ai_feedback(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_student),
):
    """Generate AI-powered personalized feedback for a result."""
    result = db.query(Result).filter(
        Result.id == result_id,
        Result.student_id == current_user.id,
    ).first()
    if not result:
        raise HTTPException(status_code=404, detail="Result not found.")

    existing = db.query(FeedbackReport).filter(FeedbackReport.result_id == result_id).first()
    if existing:
        return {"message": "Feedback already generated.", "feedback_id": existing.id}

    exam = db.query(Exam).filter(Exam.id == result.exam_id).first()
    from app.models.subject import Subject
    subject = db.query(Subject).filter(Subject.id == exam.subject_id).first()

    from app.config import settings as app_settings
    import json as _json

    try:
        feedback_data = generate_personalized_feedback(
            student_name=current_user.full_name,
            exam_title=exam.title,
            subject=subject.name,
            score=float(result.obtained_marks),
            total=float(result.total_marks),
            percentage=float(result.percentage),
            grade=result.grade,
            correct=result.correct_answers,
            wrong=result.wrong_answers,
            unattempted=result.unattempted,
        )
    except Exception as e:
        raw_error = str(e)
        logger.error(f"AI feedback generation failed: {raw_error}")

        # In development, expose the real Groq error so it can be diagnosed.
        # In production, return a generic message.
        if app_settings.DEBUG:
            raise HTTPException(
                status_code=503,
                detail=f"AI generation failed: {raw_error}",
            )
        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again in a few minutes.",
        )

    # If groq_client fell back to {} (bad JSON), still save a minimal report
    # rather than crashing — the student can retry later.
    if not feedback_data:
        raise HTTPException(
            status_code=503,
            detail="AI returned an empty response. Please try again.",
        )

    report = FeedbackReport(
        result_id=result_id,
        student_id=current_user.id,
        exam_id=result.exam_id,
        overall_feedback=feedback_data.get("overall_feedback"),
        strengths=_json.dumps(feedback_data.get("strengths", [])),
        weak_areas=_json.dumps(feedback_data.get("weak_areas", [])),
        recommendations=_json.dumps(feedback_data.get("recommendations", [])),
        topic_wise_analysis=_json.dumps(feedback_data.get("topic_wise_analysis", {})),
        study_plan=feedback_data.get("study_plan"),
        model_used=f"groq/{app_settings.GROQ_MODEL}",
    )
    db.add(report)
    result.ai_report_generated = True
    db.commit()
    db.refresh(report)

    return {"message": "Feedback generated.", "feedback_id": report.id, "feedback": feedback_data}
