"""
Report Service — PDF generation for student results using ReportLab.
"""

from sqlalchemy.orm import Session
from typing import Optional
import io
import logging
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT

from app.models.result import Result
from app.models.exam import Exam
from app.models.user import User
from app.models.feedback_report import FeedbackReport
from app.models.subject import Subject
from app.utils.security import calculate_grade
import json

logger = logging.getLogger(__name__)


def generate_result_pdf(db: Session, result_id: int, student_id: int) -> bytes:
    """
    Generate a professional PDF result report for a student.
    Returns PDF bytes ready to send as HTTP response.
    """
    result = db.query(Result).filter(Result.id == result_id, Result.student_id == student_id).first()
    if not result:
        raise ValueError(f"Result {result_id} not found for student {student_id}")

    student = db.query(User).filter(User.id == student_id).first()
    exam = db.query(Exam).filter(Exam.id == result.exam_id).first()
    subject = db.query(Subject).filter(Subject.id == exam.subject_id).first()
    feedback = db.query(FeedbackReport).filter(FeedbackReport.result_id == result_id).first()

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('title', fontSize=18, fontName='Helvetica-Bold',
                                  textColor=colors.HexColor('#1565c0'), alignment=TA_CENTER, spaceAfter=8)
    subtitle_style = ParagraphStyle('subtitle', fontSize=11, fontName='Helvetica',
                                     textColor=colors.grey, alignment=TA_CENTER, spaceAfter=20)
    section_style = ParagraphStyle('section', fontSize=12, fontName='Helvetica-Bold',
                                    textColor=colors.HexColor('#1565c0'), spaceBefore=16, spaceAfter=8)
    body_style = ParagraphStyle('body', fontSize=10, fontName='Helvetica',
                                 leading=16, spaceAfter=6)

    elements = []

    # ── Header ────────────────────────────────────────────────────────────────
    elements.append(Paragraph("AI-Enhanced Online Examination System", title_style))
    elements.append(Paragraph("Official Examination Result Report", subtitle_style))
    elements.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#1565c0')))
    elements.append(Spacer(1, 0.4*cm))

    # ── Student Info ──────────────────────────────────────────────────────────
    elements.append(Paragraph("Student Information", section_style))
    student_data = [
        ['Student Name', student.full_name, 'Email', student.email],
        ['Subject', subject.name if subject else '—', 'Subject Code', subject.code if subject else '—'],
        ['Exam', exam.title, 'Date', result.created_at.strftime('%d %B %Y')],
    ]
    info_table = Table(student_data, colWidths=[3.5*cm, 7*cm, 3.5*cm, 5.5*cm])
    info_table.setStyle(TableStyle([
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,0), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (2,0), (2,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('TEXTCOLOR', (0,0), (0,-1), colors.HexColor('#555555')),
        ('TEXTCOLOR', (2,0), (2,-1), colors.HexColor('#555555')),
        ('ROWBACKGROUNDS', (0,0), (-1,-1), [colors.HexColor('#f8f9fa'), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#dee2e6')),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 0.4*cm))

    # ── Score Summary ─────────────────────────────────────────────────────────
    elements.append(Paragraph("Score Summary", section_style))

    pct = float(result.percentage)
    grade_color = '#2e7d32' if pct >= 60 else '#e65100' if pct >= 40 else '#c62828'
    pass_fail = "PASSED ✓" if result.is_passed else "FAILED ✗"
    pf_color = '#2e7d32' if result.is_passed else '#c62828'

    score_data = [
        ['Metric', 'Value', 'Metric', 'Value'],
        ['Total Marks', str(result.total_marks), 'Marks Obtained', str(result.obtained_marks)],
        ['MCQ Marks', str(result.mcq_marks), 'Subjective Marks', str(result.subjective_marks)],
        ['Negative Marks', f"-{result.negative_marks}", 'Percentage', f"{pct}%"],
        ['Correct Answers', str(result.correct_answers), 'Wrong Answers', str(result.wrong_answers)],
        ['Unattempted', str(result.unattempted), 'Rank', f"#{result.rank_in_exam}" if result.rank_in_exam else "—"],
    ]

    score_table = Table(score_data, colWidths=[4*cm, 4.5*cm, 4*cm, 4.5*cm])
    score_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1565c0')),
        ('TEXTCOLOR', (0,0), (-1,0), colors.white),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTNAME', (0,1), (-1,-1), 'Helvetica'),
        ('FONTNAME', (0,1), (0,-1), 'Helvetica-Bold'),
        ('FONTNAME', (2,1), (2,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#f8f9fa'), colors.white]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#dee2e6')),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
        ('ALIGN', (3,0), (3,-1), 'CENTER'),
        ('PADDING', (0,0), (-1,-1), 8),
    ]))
    elements.append(score_table)
    elements.append(Spacer(1, 0.3*cm))

    # Grade Box
    grade_data = [[f"Grade: {result.grade}", f"Result: {pass_fail}", f"Percentage: {pct}%"]]
    grade_table = Table(grade_data, colWidths=[5.83*cm, 5.83*cm, 5.83*cm])
    grade_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f0f4f8')),
        ('FONTNAME', (0,0), (-1,-1), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 12),
        ('TEXTCOLOR', (0,0), (0,-1), colors.HexColor(grade_color)),
        ('TEXTCOLOR', (1,0), (1,-1), colors.HexColor(pf_color)),
        ('TEXTCOLOR', (2,0), (2,-1), colors.HexColor(grade_color)),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('PADDING', (0,0), (-1,-1), 12),
        ('BOX', (0,0), (-1,-1), 1.5, colors.HexColor('#1565c0')),
    ]))
    elements.append(grade_table)

    # ── AI Feedback ───────────────────────────────────────────────────────────
    if feedback:
        elements.append(Spacer(1, 0.5*cm))
        elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#dee2e6')))
        elements.append(Paragraph("AI-Powered Personalized Feedback", section_style))

        if feedback.overall_feedback:
            elements.append(Paragraph("<b>Overall Feedback:</b>", body_style))
            elements.append(Paragraph(feedback.overall_feedback, body_style))

        if feedback.strengths:
            try:
                strengths = json.loads(feedback.strengths) if isinstance(feedback.strengths, str) else feedback.strengths
                elements.append(Paragraph("<b>Strengths:</b>", body_style))
                for s in strengths:
                    elements.append(Paragraph(f"• {s}", body_style))
            except Exception:
                pass

        if feedback.recommendations:
            try:
                recs = json.loads(feedback.recommendations) if isinstance(feedback.recommendations, str) else feedback.recommendations
                elements.append(Paragraph("<b>Recommendations:</b>", body_style))
                for r in recs:
                    elements.append(Paragraph(f"• {r}", body_style))
            except Exception:
                pass

        if feedback.study_plan:
            elements.append(Paragraph("<b>Suggested Study Plan:</b>", body_style))
            elements.append(Paragraph(feedback.study_plan, body_style))

    # ── Footer ────────────────────────────────────────────────────────────────
    elements.append(Spacer(1, 0.5*cm))
    elements.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#dee2e6')))
    footer_style = ParagraphStyle('footer', fontSize=8, textColor=colors.grey, alignment=TA_CENTER)
    elements.append(Paragraph(
        f"Generated on {datetime.now().strftime('%d %B %Y at %I:%M %p')} | "
        "AI-Enhanced Online Examination System | MCA Final Year Project | "
        "This is a computer-generated report.",
        footer_style
    ))

    doc.build(elements)
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes
