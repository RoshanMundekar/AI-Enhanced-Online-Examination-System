"""
Examination Service — exam CRUD, question management, enrollment.
"""

from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, and_
from fastapi import HTTPException, status
from typing import List, Optional, Dict, Any
from datetime import datetime
import random

from app.models.exam import Exam, ExamStatus
from app.models.exam_question import ExamQuestion
from app.models.exam_enrollment import ExamEnrollment
from app.models.question_bank import QuestionBank, QuestionType
from app.models.attempt import Attempt, AttemptStatus
from app.models.answer import Answer
from app.models.result import Result
from app.models.user import User
from app.schemas.exam import ExamCreate, ExamUpdate
from app.utils.security import calculate_grade
import logging

logger = logging.getLogger(__name__)


def create_exam(db: Session, data: ExamCreate, creator_id: int) -> Exam:
    """Create a new exam in DRAFT status."""
    if data.end_datetime <= data.start_datetime:
        raise HTTPException(status_code=400, detail="End time must be after start time.")
    if data.passing_marks > data.total_marks:
        raise HTTPException(status_code=400, detail="Passing marks cannot exceed total marks.")

    exam = Exam(
        title=data.title,
        description=data.description,
        subject_id=data.subject_id,
        created_by=creator_id,
        start_datetime=data.start_datetime,
        end_datetime=data.end_datetime,
        duration_minutes=data.duration_minutes,
        total_marks=data.total_marks,
        passing_marks=data.passing_marks,
        negative_marking=data.negative_marking,
        negative_marks_per_q=data.negative_marks_per_q,
        shuffle_questions=data.shuffle_questions,
        shuffle_options=data.shuffle_options,
        allow_review=data.allow_review,
        tab_switch_limit=data.tab_switch_limit,
        fullscreen_required=data.fullscreen_required,
        webcam_required=data.webcam_required,
        instructions=data.instructions,
        status=ExamStatus.draft,
    )
    db.add(exam)
    db.commit()
    db.refresh(exam)
    logger.info(f"Exam created: id={exam.id} by user={creator_id}")
    return exam


def add_questions_to_exam(db: Session, exam_id: int, question_ids: List[int], teacher_id: int) -> int:
    """Add questions from question bank to an exam. Returns count added."""
    exam = _get_exam_or_404(db, exam_id)
    if exam.status not in (ExamStatus.draft,):
        raise HTTPException(status_code=400, detail="Can only modify questions of a draft exam.")

    added = 0
    for order, qid in enumerate(question_ids, start=1):
        q = db.query(QuestionBank).filter(QuestionBank.id == qid, QuestionBank.is_active == True).first()
        if q is None:
            continue
        existing = db.query(ExamQuestion).filter(
            ExamQuestion.exam_id == exam_id,
            ExamQuestion.question_id == qid,
        ).first()
        if existing:
            continue
        eq = ExamQuestion(exam_id=exam_id, question_id=qid, order_number=order, marks=float(q.marks))
        db.add(eq)
        added += 1

    # Flush so pending inserts are visible to the count query (autoflush=False)
    db.flush()
    _update_exam_question_counts(db, exam)
    db.commit()
    return added


def _update_exam_question_counts(db: Session, exam: Exam) -> None:
    """Sync exam.total_questions, mcq_count, subjective_count from exam_questions."""
    eqs = db.query(ExamQuestion).filter(ExamQuestion.exam_id == exam.id).all()
    q_ids = [eq.question_id for eq in eqs]
    exam.total_questions = len(q_ids)
    if q_ids:
        mcq_count = db.query(func.count(QuestionBank.id)).filter(
            QuestionBank.id.in_(q_ids),
            QuestionBank.question_type == QuestionType.mcq,
        ).scalar() or 0
        exam.mcq_count = mcq_count
        exam.subjective_count = exam.total_questions - mcq_count


def publish_exam(db: Session, exam_id: int, teacher_id: int) -> Exam:
    """Publish a draft exam (makes it visible to students)."""
    exam = _get_exam_or_404(db, exam_id)
    if exam.total_questions == 0:
        raise HTTPException(status_code=400, detail="Cannot publish an exam with no questions.")
    if exam.status != ExamStatus.draft:
        raise HTTPException(status_code=400, detail=f"Cannot publish exam in '{exam.status}' status.")
    exam.status = ExamStatus.published
    db.commit()
    db.refresh(exam)
    return exam


def enroll_student(db: Session, exam_id: int, student_id: int) -> ExamEnrollment:
    """Enroll a student in an exam."""
    exam = _get_exam_or_404(db, exam_id)
    if exam.status not in (ExamStatus.published, ExamStatus.active):
        raise HTTPException(status_code=400, detail="Exam is not open for enrollment.")

    existing = db.query(ExamEnrollment).filter(
        ExamEnrollment.exam_id == exam_id,
        ExamEnrollment.student_id == student_id,
    ).first()
    if existing:
        return existing

    enrollment = ExamEnrollment(exam_id=exam_id, student_id=student_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment


def start_exam_attempt(db: Session, exam_id: int, student_id: int) -> Dict[str, Any]:
    """
    Start an exam attempt. Returns attempt object + ordered questions.
    Questions and MCQ options are shuffled if configured.
    """
    exam = _get_exam_or_404(db, exam_id)

    # start/end_datetime are stored as local time (browser datetime-local input).
    # Use datetime.now() (local, naive) for the window check so the comparison
    # is in the same timezone as the stored values.
    # datetime.utcnow() is kept separately for elapsed-time math because
    # attempt.started_at uses default=datetime.utcnow and must stay consistent.
    now_local = datetime.now()
    now_utc   = datetime.utcnow()

    if exam.status not in (ExamStatus.published, ExamStatus.active):
        raise HTTPException(status_code=400, detail="This exam is not currently available.")
    if now_local < exam.start_datetime:
        fmt = exam.start_datetime.strftime("%d %b %Y at %I:%M %p")
        raise HTTPException(status_code=400, detail=f"Exam has not started yet. It opens on {fmt}.")
    if now_local > exam.end_datetime:
        raise HTTPException(status_code=400, detail="Exam window has closed. The deadline has passed.")

    # Check enrollment
    enrollment = db.query(ExamEnrollment).filter(
        ExamEnrollment.exam_id == exam_id,
        ExamEnrollment.student_id == student_id,
    ).first()
    if not enrollment:
        raise HTTPException(status_code=403, detail="You are not enrolled in this exam.")

    # Check for existing attempt
    existing_attempt = db.query(Attempt).filter(
        Attempt.exam_id == exam_id,
        Attempt.student_id == student_id,
    ).first()
    if existing_attempt:
        if existing_attempt.status in (AttemptStatus.submitted, AttemptStatus.auto_submitted):
            raise HTTPException(status_code=400, detail="You have already submitted this exam.")
        if existing_attempt.status == AttemptStatus.terminated:
            # Reset the terminated attempt so the student can retry
            existing_attempt.status = AttemptStatus.in_progress
            existing_attempt.tab_switch_count = 0
            existing_attempt.suspicious_activity = False
            db.commit()
        # Resume in-progress (or just-reset) attempt
        attempt = existing_attempt
    else:
        attempt = Attempt(exam_id=exam_id, student_id=student_id, status=AttemptStatus.in_progress)
        db.add(attempt)
        # Mark exam as active if within window
        if exam.status == ExamStatus.published:
            exam.status = ExamStatus.active
        db.commit()
        db.refresh(attempt)

    # Load questions with shuffling
    exam_questions = (
        db.query(ExamQuestion)
        .options(joinedload(ExamQuestion.question))
        .filter(ExamQuestion.exam_id == exam_id)
        .order_by(ExamQuestion.order_number)
        .all()
    )

    questions_list = [eq for eq in exam_questions]
    if exam.shuffle_questions:
        random.shuffle(questions_list)

    # Load existing answers
    existing_answers = {
        a.question_id: a for a in db.query(Answer).filter(Answer.attempt_id == attempt.id).all()
    }

    questions_data = []
    for eq in questions_list:
        q = eq.question
        options = None
        if q.question_type == QuestionType.mcq:
            opts = [
                {"key": "A", "text": q.option_a},
                {"key": "B", "text": q.option_b},
                {"key": "C", "text": q.option_c},
                {"key": "D", "text": q.option_d},
            ]
            if exam.shuffle_options:
                random.shuffle(opts)
            options = opts

        saved_answer = existing_answers.get(q.id)
        questions_data.append({
            "question_id": q.id,
            "question_text": q.question_text,
            "question_type": q.question_type,
            "difficulty": q.difficulty,
            "marks": float(eq.marks),
            "options": options,
            "saved_option": saved_answer.selected_option if saved_answer else None,
            "saved_text": saved_answer.answer_text if saved_answer else None,
        })

    # Calculate remaining time using UTC so it stays consistent with
    # attempt.started_at which is set via default=datetime.utcnow.
    elapsed_seconds = int((now_utc - attempt.started_at).total_seconds())
    remaining_seconds = max(0, exam.duration_minutes * 60 - elapsed_seconds)

    return {
        "attempt_id": attempt.id,
        "exam": exam,
        "questions": questions_data,
        "remaining_seconds": remaining_seconds,
        "tab_switch_count": attempt.tab_switch_count,
        "tab_switch_limit": exam.tab_switch_limit,
    }


def save_answer(db: Session, attempt_id: int, question_id: int,
                student_id: int, selected_option: Optional[str] = None,
                answer_text: Optional[str] = None) -> Optional[Answer]:
    """Auto-save a student's answer (upsert). Returns None if attempt is no longer active."""
    attempt = db.query(Attempt).filter(
        Attempt.id == attempt_id,
        Attempt.student_id == student_id,
    ).first()
    if not attempt:
        raise HTTPException(status_code=404, detail="Attempt not found.")
    # Silently skip — attempt may have been submitted or terminated already
    if attempt.status != AttemptStatus.in_progress:
        return None

    existing = db.query(Answer).filter(
        Answer.attempt_id == attempt_id,
        Answer.question_id == question_id,
    ).first()

    if existing:
        existing.selected_option = selected_option
        existing.answer_text = answer_text
        db.commit()
        return existing
    else:
        answer = Answer(
            attempt_id=attempt_id,
            question_id=question_id,
            selected_option=selected_option,
            answer_text=answer_text,
        )
        db.add(answer)
        db.commit()
        db.refresh(answer)
        return answer


def record_tab_switch(db: Session, attempt_id: int, student_id: int) -> Dict[str, Any]:
    """Increment tab switch counter. Returns warning info."""
    attempt = db.query(Attempt).filter(
        Attempt.id == attempt_id,
        Attempt.student_id == student_id,
        Attempt.status == AttemptStatus.in_progress,
    ).first()
    if not attempt:
        return {"terminated": False}

    exam = db.query(Exam).filter(Exam.id == attempt.exam_id).first()
    attempt.tab_switch_count += 1

    if attempt.tab_switch_count >= exam.tab_switch_limit:
        attempt.suspicious_activity = True
        # Auto-terminate on limit breach
        attempt.status = AttemptStatus.terminated
        attempt.submitted_at = datetime.utcnow()
        db.commit()
        return {"terminated": True, "count": attempt.tab_switch_count, "limit": exam.tab_switch_limit}

    db.commit()
    return {
        "terminated": False,
        "count": attempt.tab_switch_count,
        "limit": exam.tab_switch_limit,
        "remaining": exam.tab_switch_limit - attempt.tab_switch_count,
    }


def submit_exam(db: Session, attempt_id: int, student_id: int, auto: bool = False) -> Result:
    """
    Submit the exam attempt.
    Evaluates MCQ answers immediately. Subjective evaluation is async via AI.
    """
    attempt = db.query(Attempt).filter(
        Attempt.id == attempt_id,
        Attempt.student_id == student_id,
        Attempt.status == AttemptStatus.in_progress,
    ).first()
    if not attempt:
        # If already submitted, return the existing result (handles double-submit race condition)
        existing_result = db.query(Result).filter(
            Result.attempt_id == attempt_id,
            Result.student_id == student_id,
        ).first()
        if existing_result:
            return existing_result
        raise HTTPException(status_code=404, detail="Active attempt not found.")

    exam = db.query(Exam).options(joinedload(Exam.exam_questions)).filter(Exam.id == attempt.exam_id).first()

    # Update attempt status
    now = datetime.utcnow()
    attempt.status = AttemptStatus.auto_submitted if auto else AttemptStatus.submitted
    attempt.submitted_at = now
    attempt.time_taken_seconds = int((now - attempt.started_at).total_seconds())

    # Load all exam questions and student answers
    eq_map = {eq.question_id: eq for eq in exam.exam_questions}
    answers = db.query(Answer).filter(Answer.attempt_id == attempt_id).all()
    answer_map = {a.question_id: a for a in answers}

    total_marks = float(exam.total_marks)
    obtained_marks = 0.0
    mcq_marks = 0.0
    negative_marks = 0.0
    correct = 0
    wrong = 0
    unattempted = 0

    for qid, eq in eq_map.items():
        q = db.query(QuestionBank).filter(QuestionBank.id == qid).first()
        answer = answer_map.get(qid)
        q_marks = float(eq.marks)

        if q.question_type == QuestionType.mcq:
            if not answer or not answer.selected_option:
                unattempted += 1
            elif answer.selected_option == q.correct_option:
                answer.marks_awarded = q_marks
                answer.is_correct = True
                obtained_marks += q_marks
                mcq_marks += q_marks
                correct += 1
            else:
                answer.is_correct = False
                if exam.negative_marking:
                    penalty = float(exam.negative_marks_per_q)
                    answer.marks_awarded = -penalty
                    obtained_marks -= penalty
                    negative_marks += penalty
                else:
                    answer.marks_awarded = 0.0
                wrong += 1
        else:
            # Subjective: marks awarded after AI evaluation
            if not answer or not answer.answer_text:
                unattempted += 1
            # marks_awarded stays None until AI evaluates

    obtained_marks = max(0.0, obtained_marks)
    percentage = round((obtained_marks / total_marks) * 100, 2) if total_marks > 0 else 0.0

    attempt.total_marks = total_marks
    attempt.obtained_marks = obtained_marks
    attempt.percentage = percentage
    attempt.is_passed = obtained_marks >= float(exam.passing_marks)

    result = Result(
        attempt_id=attempt.id,
        student_id=student_id,
        exam_id=exam.id,
        total_marks=total_marks,
        obtained_marks=obtained_marks,
        mcq_marks=mcq_marks,
        subjective_marks=0.0,
        negative_marks=negative_marks,
        percentage=percentage,
        grade=calculate_grade(percentage),
        is_passed=attempt.is_passed,
        correct_answers=correct,
        wrong_answers=wrong,
        unattempted=unattempted,
        time_taken_seconds=attempt.time_taken_seconds,
        published=True,
    )
    db.add(result)
    db.commit()
    db.refresh(result)

    logger.info(f"Exam submitted: attempt={attempt_id} student={student_id} score={obtained_marks}/{total_marks}")
    return result


def _get_exam_or_404(db: Session, exam_id: int) -> Exam:
    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")
    return exam
