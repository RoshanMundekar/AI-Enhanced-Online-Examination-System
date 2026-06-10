"""
Reports Router — PDF generation and analytics endpoints.
"""

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import Response
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from typing import Optional

from app.database import get_db
from app.models.user import User
from app.models.result import Result
from app.models.exam import Exam
from app.models.attempt import AttemptStatus
from app.services.report_service import generate_result_pdf
from app.utils.dependencies import get_current_active_user, require_teacher

router = APIRouter(prefix="/api/reports", tags=["Reports"])


@router.get("/student/result/{result_id}/pdf")
async def download_result_pdf(
    result_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Download a student's result as a PDF."""
    try:
        pdf_bytes = generate_result_pdf(db, result_id, current_user.id)
        return Response(
            content=pdf_bytes,
            media_type="application/pdf",
            headers={
                "Content-Disposition": f'attachment; filename="result_{result_id}.pdf"',
                "Content-Length": str(len(pdf_bytes)),
            }
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"PDF generation failed: {str(e)}")


@router.get("/analytics/exam/{exam_id}")
async def exam_analytics(
    exam_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_teacher),
):
    """Detailed analytics for a specific exam."""
    results = db.query(Result).filter(Result.exam_id == exam_id).all()
    if not results:
        return {"exam_id": exam_id, "total_students": 0}

    percentages = [float(r.percentage) for r in results]
    passed = sum(1 for r in results if r.is_passed)
    grades = {}
    for r in results:
        grades[r.grade] = grades.get(r.grade, 0) + 1

    # Score distribution buckets
    buckets = {"0-40": 0, "40-60": 0, "60-80": 0, "80-100": 0}
    for p in percentages:
        if p < 40: buckets["0-40"] += 1
        elif p < 60: buckets["40-60"] += 1
        elif p < 80: buckets["60-80"] += 1
        else: buckets["80-100"] += 1

    return {
        "exam_id": exam_id,
        "total_students": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "pass_rate": round((passed / len(results)) * 100, 2),
        "average": round(sum(percentages) / len(percentages), 2),
        "highest": round(max(percentages), 2),
        "lowest": round(min(percentages), 2),
        "median": round(sorted(percentages)[len(percentages)//2], 2),
        "grade_distribution": grades,
        "score_distribution": buckets,
    }


@router.get("/analytics/student/{student_id}")
async def student_analytics(
    student_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """Analytics for a specific student (student views own, teacher/admin views any)."""
    if current_user.role == "student" and current_user.id != student_id:
        raise HTTPException(status_code=403, detail="Access denied.")

    results = db.query(Result).filter(Result.student_id == student_id, Result.published == True).all()
    if not results:
        return {"student_id": student_id, "total_exams": 0}

    percentages = [float(r.percentage) for r in results]
    return {
        "student_id": student_id,
        "total_exams": len(results),
        "passed": sum(1 for r in results if r.is_passed),
        "failed": sum(1 for r in results if not r.is_passed),
        "average": round(sum(percentages) / len(percentages), 2),
        "highest": round(max(percentages), 2),
        "lowest": round(min(percentages), 2),
        "trend": [{"percentage": float(r.percentage), "date": r.created_at.isoformat()} for r in results],
    }
