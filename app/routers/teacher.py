"""
Teacher Router — exam management, question bank, AI generation, results.
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func, desc
from typing import List, Optional

from app.database import get_db
from app.models.user import User, UserRole
from app.models.exam import Exam, ExamStatus
from app.models.question_bank import QuestionBank, QuestionType
from app.models.subject import Subject
from app.models.result import Result
from app.models.attempt import Attempt, AttemptStatus
from app.models.answer import Answer
from app.models.feedback_report import FeedbackReport
from app.schemas.exam import (
    ExamCreate, ExamUpdate, ExamResponse,
    QuestionBankCreate, QuestionResponse,
    AddQuestionsToExam, AIGenerateRequest,
)
from app.services.exam_service import (
    create_exam, publish_exam, add_questions_to_exam, enroll_student,
)
from app.ai_engine.question_generator import generate_mcq_questions, generate_subjective_questions
from app.ai_engine.answer_evaluator import evaluate_subjective_answer, generate_personalized_feedback
from app.utils.dependencies import require_teacher
from app.utils.security import calculate_grade
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/teacher", tags=["Teacher"])


# ── Teacher Dashboard ────────────────────────────────────────────────────────

@router.get("/dashboard/stats")
async def teacher_dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    my_exams = db.query(func.count(Exam.id)).filter(Exam.created_by == current_user.id).scalar() or 0
    published = db.query(func.count(Exam.id)).filter(
        Exam.created_by == current_user.id,
        Exam.status.in_([ExamStatus.published, ExamStatus.active]),
    ).scalar() or 0
    total_questions = db.query(func.count(QuestionBank.id)).filter(QuestionBank.created_by == current_user.id).scalar() or 0
    ai_generated = db.query(func.count(QuestionBank.id)).filter(
        QuestionBank.created_by == current_user.id,
        QuestionBank.is_ai_generated == True,
    ).scalar() or 0

    recent_exams = (
        db.query(Exam)
        .filter(Exam.created_by == current_user.id)
        .order_by(desc(Exam.created_at))
        .limit(5)
        .all()
    )

    return {
        "total_exams": my_exams,
        "published_exams": published,
        "total_questions": total_questions,
        "ai_generated_questions": ai_generated,
        "recent_exams": [
            {"id": e.id, "title": e.title, "status": e.status, "start": e.start_datetime.isoformat()}
            for e in recent_exams
        ],
    }


# ── Exam Management ──────────────────────────────────────────────────────────

@router.get("/exams", response_model=List[ExamResponse])
async def list_my_exams(
    status: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    query = db.query(Exam).filter(Exam.created_by == current_user.id)
    if status:
        query = query.filter(Exam.status == status)
    return query.order_by(desc(Exam.created_at)).all()


@router.post("/exams", response_model=ExamResponse, status_code=201)
async def create_new_exam(
    data: ExamCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    # Verify teacher has access to this subject
    subject = db.query(Subject).filter(Subject.id == data.subject_id, Subject.is_active == True).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found.")
    return create_exam(db, data, current_user.id)


@router.get("/exams/{exam_id}", response_model=ExamResponse)
async def get_exam_detail(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")
    return exam


@router.put("/exams/{exam_id}", response_model=ExamResponse)
async def update_exam(
    exam_id: int,
    data: ExamUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")
    if exam.status not in (ExamStatus.draft,):
        raise HTTPException(status_code=400, detail="Only draft exams can be edited.")
    for field, value in data.model_dump(exclude_unset=True).items():
        setattr(exam, field, value)
    db.commit()
    db.refresh(exam)
    return exam


@router.post("/exams/{exam_id}/publish")
async def publish_exam_endpoint(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    exam = publish_exam(db, exam_id, current_user.id)
    return {"message": f"Exam '{exam.title}' published successfully.", "exam_id": exam.id}


@router.delete("/exams/{exam_id}", status_code=204)
async def delete_exam_endpoint(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    from app.models.attempt import Attempt
    from app.models.feedback_report import FeedbackReport

    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")

    # Delete feedback reports linked to this exam
    db.query(FeedbackReport).filter(FeedbackReport.exam_id == exam_id).delete(synchronize_session=False)

    # Delete attempts (cascades to answers + results via ORM cascade)
    attempts = db.query(Attempt).filter(Attempt.exam_id == exam_id).all()
    for attempt in attempts:
        db.delete(attempt)
    db.flush()

    # Delete exam (cascades to exam_questions + enrollments)
    db.delete(exam)
    db.commit()


@router.post("/exams/{exam_id}/questions")
async def add_exam_questions(
    exam_id: int,
    data: AddQuestionsToExam,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")
    if exam.status != ExamStatus.draft:
        raise HTTPException(status_code=400, detail="Can only add questions to a draft exam.")
    added = add_questions_to_exam(db, exam_id, data.question_ids, current_user.id)
    return {"added": added, "message": f"{added} question(s) added to exam."}


@router.get("/exams/{exam_id}/questions")
async def get_exam_questions(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    from app.models.exam_question import ExamQuestion
    eqs = (
        db.query(ExamQuestion)
        .options(joinedload(ExamQuestion.question))
        .filter(ExamQuestion.exam_id == exam_id)
        .order_by(ExamQuestion.order_number)
        .all()
    )
    return [
        {
            "eq_id": eq.id,
            "question_id": eq.question.id,
            "question_text": eq.question.question_text,
            # Explicitly convert enums to plain strings so JS receives "mcq"/"easy"/etc.
            # (plain-dict returns bypass Pydantic, so str-enum .value must be forced)
            "question_type": str(eq.question.question_type.value),
            "difficulty": str(eq.question.difficulty.value),
            "marks": float(eq.marks),
            "correct_option": str(eq.question.correct_option.value) if eq.question.correct_option else None,
        }
        for eq in eqs
    ]


@router.delete("/exams/{exam_id}/questions/{eq_id}", status_code=204)
async def remove_exam_question(
    exam_id: int,
    eq_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    from app.models.exam_question import ExamQuestion
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")
    if exam.status != ExamStatus.draft:
        raise HTTPException(status_code=400, detail="Cannot modify questions of a published exam.")
    eq = db.query(ExamQuestion).filter(ExamQuestion.id == eq_id, ExamQuestion.exam_id == exam_id).first()
    if not eq:
        raise HTTPException(status_code=404, detail="Question not found in exam.")
    db.delete(eq)
    # Flush so the pending delete is visible to the count query (autoflush=False)
    db.flush()
    from app.services.exam_service import _update_exam_question_counts
    _update_exam_question_counts(db, exam)
    db.commit()


@router.post("/exams/{exam_id}/enroll-all-students")
async def enroll_all_course_students(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    """Enroll all students of the exam's subject course."""
    from app.models.subject import Subject
    from app.models.student_profile import StudentProfile
    from app.models.exam_enrollment import ExamEnrollment

    exam = db.query(Exam).filter(Exam.id == exam_id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")

    subject = db.query(Subject).filter(Subject.id == exam.subject_id).first()
    students = db.query(StudentProfile).filter(StudentProfile.course_id == subject.course_id).all()
    enrolled = 0
    for sp in students:
        existing = db.query(ExamEnrollment).filter(
            ExamEnrollment.exam_id == exam_id,
            ExamEnrollment.student_id == sp.user_id,
        ).first()
        if not existing:
            db.add(ExamEnrollment(exam_id=exam_id, student_id=sp.user_id))
            enrolled += 1
    db.commit()
    return {"enrolled": enrolled, "total_students": len(students)}


# ── Question Bank ────────────────────────────────────────────────────────────

@router.get("/questions", response_model=List[QuestionResponse])
async def list_questions(
    subject_id: Optional[int] = None,
    question_type: Optional[str] = None,
    difficulty: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    query = db.query(QuestionBank).filter(
        QuestionBank.created_by == current_user.id,
        QuestionBank.is_active == True,
    )
    if subject_id:
        query = query.filter(QuestionBank.subject_id == subject_id)
    if question_type:
        query = query.filter(QuestionBank.question_type == question_type)
    if difficulty:
        query = query.filter(QuestionBank.difficulty == difficulty)
    return query.order_by(desc(QuestionBank.created_at)).all()


@router.post("/questions", response_model=QuestionResponse, status_code=201)
async def create_question(
    data: QuestionBankCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    if data.question_type == "mcq":
        if not all([data.option_a, data.option_b, data.option_c, data.option_d, data.correct_option]):
            raise HTTPException(status_code=400, detail="MCQ requires all 4 options and a correct option.")
    elif data.question_type == "subjective":
        if not data.model_answer:
            raise HTTPException(status_code=400, detail="Subjective question requires a model answer.")

    question = QuestionBank(
        subject_id=data.subject_id,
        created_by=current_user.id,
        question_text=data.question_text,
        question_type=data.question_type,
        difficulty=data.difficulty,
        marks=data.marks,
        option_a=data.option_a,
        option_b=data.option_b,
        option_c=data.option_c,
        option_d=data.option_d,
        correct_option=data.correct_option,
        model_answer=data.model_answer,
        keywords=data.keywords,
        topic=data.topic,
        is_ai_generated=False,
    )
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


@router.delete("/questions", status_code=200)
async def delete_all_questions(
    subject_id: Optional[int] = None,
    question_type: Optional[str] = None,
    difficulty: Optional[str] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    query = db.query(QuestionBank).filter(
        QuestionBank.created_by == current_user.id,
        QuestionBank.is_active == True,
    )
    if subject_id:
        query = query.filter(QuestionBank.subject_id == subject_id)
    if question_type:
        query = query.filter(QuestionBank.question_type == question_type)
    if difficulty:
        query = query.filter(QuestionBank.difficulty == difficulty)
    count = query.count()
    if count == 0:
        return {"deleted": 0, "message": "No questions to delete."}
    query.update({"is_active": False}, synchronize_session=False)
    db.commit()
    return {"deleted": count, "message": f"{count} question(s) deleted."}


@router.delete("/questions/{question_id}", status_code=204)
async def delete_question(
    question_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    question = db.query(QuestionBank).filter(
        QuestionBank.id == question_id,
        QuestionBank.created_by == current_user.id,
    ).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found.")
    question.is_active = False  # Soft delete
    db.commit()


# ── AI Question Generation ───────────────────────────────────────────────────

@router.post("/ai/generate-questions")
async def ai_generate_questions(
    data: AIGenerateRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    """Generate questions using Groq AI and save to question bank."""
    subject = db.query(Subject).filter(Subject.id == data.subject_id, Subject.is_active == True).first()
    if not subject:
        raise HTTPException(status_code=404, detail="Subject not found.")

    try:
        if data.question_type == "mcq":
            ai_questions = generate_mcq_questions(
                subject=subject.name,
                topic=data.topic,
                difficulty=data.difficulty,
                count=data.count,
            )
        else:
            ai_questions = generate_subjective_questions(
                subject=subject.name,
                topic=data.topic,
                difficulty=data.difficulty,
                count=data.count,
            )
    except Exception as e:
        logger.error(f"AI generation failed: {e}")
        raise HTTPException(status_code=503, detail=f"AI generation failed: {str(e)}")

    saved = []
    for q_data in ai_questions:
        question = QuestionBank(
            subject_id=data.subject_id,
            created_by=current_user.id,
            question_text=q_data["question_text"],
            question_type=data.question_type,
            difficulty=data.difficulty,
            marks=data.marks_per_question,
            topic=q_data.get("topic", data.topic),
            is_ai_generated=True,
        )
        if data.question_type == "mcq":
            question.option_a = q_data.get("option_a")
            question.option_b = q_data.get("option_b")
            question.option_c = q_data.get("option_c")
            question.option_d = q_data.get("option_d")
            question.correct_option = q_data.get("correct_option")
        else:
            question.model_answer = q_data.get("model_answer")
            question.keywords = q_data.get("keywords")

        db.add(question)
        db.flush()
        saved.append({"id": question.id, "question_text": question.question_text[:100]})

    db.commit()
    return {"generated": len(saved), "questions": saved, "message": f"{len(saved)} questions generated and saved."}


# ── Results & Analytics ──────────────────────────────────────────────────────

@router.get("/exams/{exam_id}/results")
async def get_exam_results(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")

    results = (
        db.query(Result)
        .options(joinedload(Result.student))
        .filter(Result.exam_id == exam_id)
        .order_by(desc(Result.percentage))
        .all()
    )

    # Compute ranks
    result_list = []
    for rank, r in enumerate(results, start=1):
        result_list.append({
            "rank": rank,
            "student_id": r.student_id,
            "student_name": r.student.full_name,
            "student_email": r.student.email,
            "obtained_marks": float(r.obtained_marks),
            "total_marks": float(r.total_marks),
            "percentage": float(r.percentage),
            "grade": r.grade,
            "is_passed": r.is_passed,
            "correct_answers": r.correct_answers,
            "wrong_answers": r.wrong_answers,
            "unattempted": r.unattempted,
        })

    avg_pct = sum(r["percentage"] for r in result_list) / len(result_list) if result_list else 0
    pass_count = sum(1 for r in result_list if r["is_passed"])

    from app.models.exam_enrollment import ExamEnrollment as _EE
    total_enrolled = (
        db.query(func.count(_EE.id))
        .filter(_EE.exam_id == exam_id)
        .scalar() or 0
    )

    return {
        "exam_id": exam_id,
        "exam_title": exam.title,
        "total_enrolled": total_enrolled,
        "total_appeared": len(results),
        "pass_count": pass_count,
        "fail_count": len(results) - pass_count,
        "average_percentage": round(avg_pct, 2),
        "highest_score": result_list[0]["percentage"] if result_list else 0,
        "lowest_score": result_list[-1]["percentage"] if result_list else 0,
        "results": result_list,
    }


@router.post("/exams/{exam_id}/evaluate-subjective")
async def evaluate_subjective_answers(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    """Trigger AI evaluation of all subjective answers for an exam."""
    from app.models.exam_question import ExamQuestion

    exam = db.query(Exam).filter(Exam.id == exam_id, Exam.created_by == current_user.id).first()
    if not exam:
        raise HTTPException(status_code=404, detail="Exam not found.")

    # Get all subjective questions in this exam
    subj_eqs = (
        db.query(ExamQuestion)
        .join(QuestionBank, ExamQuestion.question_id == QuestionBank.id)
        .filter(ExamQuestion.exam_id == exam_id, QuestionBank.question_type == QuestionType.subjective)
        .all()
    )

    if not subj_eqs:
        return {"message": "No subjective questions in this exam.", "evaluated": 0}

    evaluated_count = 0
    for eq in subj_eqs:
        q = db.query(QuestionBank).filter(QuestionBank.id == eq.question_id).first()
        # Get all unevaluated answers for this question
        answers = (
            db.query(Answer)
            .join(Attempt, Answer.attempt_id == Attempt.id)
            .filter(
                Answer.question_id == q.id,
                Attempt.exam_id == exam_id,
                Attempt.status.in_([AttemptStatus.submitted, AttemptStatus.auto_submitted]),
                Answer.ai_score == None,
                Answer.answer_text != None,
            )
            .all()
        )
        for ans in answers:
            try:
                result = evaluate_subjective_answer(
                    question=q.question_text,
                    model_answer=q.model_answer or "",
                    student_answer=ans.answer_text or "",
                    keywords=q.keywords or "",
                    max_marks=float(eq.marks),
                )
                ans.ai_score = result["score"]
                ans.marks_awarded = result["score"]
                ans.ai_explanation = result.get("explanation", "")
                ans.ai_feedback = result.get("feedback", "")
                ans.is_correct = result["score"] >= (float(eq.marks) * 0.5)
                evaluated_count += 1
            except Exception as e:
                logger.error(f"Failed to evaluate answer id={ans.id}: {e}")

    # Update result totals for all attempts in this exam
    _update_result_subjective_scores(db, exam_id)
    db.commit()

    return {"evaluated": evaluated_count, "message": f"AI evaluated {evaluated_count} subjective answers."}


def _update_result_subjective_scores(db: Session, exam_id: int):
    """Recalculate result.subjective_marks and obtained_marks after AI evaluation."""
    results = db.query(Result).filter(Result.exam_id == exam_id).all()
    for r in results:
        attempt = db.query(Attempt).filter(Attempt.id == r.attempt_id).first()
        subj_total = 0.0
        answers = db.query(Answer).filter(Answer.attempt_id == attempt.id).all()
        for ans in answers:
            q = db.query(QuestionBank).filter(QuestionBank.id == ans.question_id).first()
            if q.question_type == QuestionType.subjective and ans.ai_score is not None:
                subj_total += float(ans.ai_score)
        r.subjective_marks = subj_total
        r.obtained_marks = float(r.mcq_marks) + subj_total - float(r.negative_marks)
        r.obtained_marks = max(0.0, r.obtained_marks)
        r.percentage = round((r.obtained_marks / float(r.total_marks)) * 100, 2)
        r.grade = calculate_grade(float(r.percentage))
        r.is_passed = r.obtained_marks >= float(db.query(Exam).filter(Exam.id == exam_id).first().passing_marks)
