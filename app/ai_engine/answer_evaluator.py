"""
AI Answer Evaluator — uses Groq/Llama to evaluate subjective answers.
Provides score, explanation, and constructive feedback.
"""

from typing import Dict, Any
from app.ai_engine.groq_client import chat_completion, extract_json_from_response
import logging

logger = logging.getLogger(__name__)

EVALUATOR_SYSTEM_PROMPT = """You are an expert university examiner evaluating student answers.
Your evaluation must be fair, consistent, and constructive.

Evaluation criteria:
1. Correctness — factual accuracy of the answer
2. Completeness — coverage of key concepts and points
3. Clarity — clarity of expression and organization
4. Depth — analytical depth and understanding shown

You must output ONLY valid JSON in this format:
{
  "score": <float 0 to max_marks>,
  "percentage": <float 0 to 100>,
  "correctness_score": <1-10>,
  "completeness_score": <1-10>,
  "clarity_score": <1-10>,
  "explanation": "Detailed explanation of how marks were awarded...",
  "feedback": "Constructive, encouraging feedback for the student...",
  "missing_points": ["point1", "point2"],
  "strengths": ["strength1", "strength2"]
}"""


def evaluate_subjective_answer(
    question: str,
    model_answer: str,
    student_answer: str,
    keywords: str,
    max_marks: float,
) -> Dict[str, Any]:
    """
    Evaluate a student's subjective answer using AI.

    Args:
        question: The examination question
        model_answer: The ideal/model answer provided by the teacher
        student_answer: The student's actual answer
        keywords: Comma-separated important keywords expected in the answer
        max_marks: Maximum marks for this question

    Returns:
        Dict with score, explanation, feedback, and analysis
    """
    if not student_answer or not student_answer.strip():
        return {
            "score": 0.0,
            "percentage": 0.0,
            "correctness_score": 0,
            "completeness_score": 0,
            "clarity_score": 0,
            "explanation": "No answer provided by student.",
            "feedback": "You did not attempt this question. Review the topic and practice writing detailed answers.",
            "missing_points": [],
            "strengths": [],
        }

    user_prompt = f"""Evaluate this student answer:

QUESTION:
{question}

MODEL ANSWER (reference):
{model_answer}

IMPORTANT KEYWORDS (should be present): {keywords}

STUDENT'S ANSWER:
{student_answer}

MAXIMUM MARKS: {max_marks}

Evaluate the student answer against the model answer. Consider partial credit.
Award marks proportionally based on how well key concepts are covered.
Be encouraging in feedback while being accurate in scoring.

Return ONLY valid JSON."""

    response = chat_completion(
        messages=[
            {"role": "system", "content": EVALUATOR_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,  # Lower temperature for consistent scoring
        max_tokens=1500,
    )

    result = extract_json_from_response(response)

    # Clamp score to valid range
    result["score"] = min(float(max_marks), max(0.0, float(result.get("score", 0))))
    result["percentage"] = round((result["score"] / max_marks) * 100, 2) if max_marks > 0 else 0.0

    logger.info(f"Evaluated answer: score={result['score']}/{max_marks}")
    return result


# ── Personalized Feedback Generator ──────────────────────────────────────────

FEEDBACK_SYSTEM_PROMPT = """You are an expert academic counselor and mentor.
Based on a student's exam performance data, generate personalized, motivating, and actionable feedback.

Output ONLY valid JSON:
{
  "overall_feedback": "Comprehensive assessment paragraph...",
  "strengths": ["strength 1", "strength 2", "strength 3"],
  "weak_areas": ["weak area 1", "weak area 2"],
  "recommendations": ["recommendation 1", "recommendation 2", "recommendation 3"],
  "topic_wise_analysis": {"topic1": "analysis...", "topic2": "analysis..."},
  "study_plan": "Structured study plan for improvement...",
  "motivational_message": "Encouraging message..."
}"""


def generate_personalized_feedback(
    student_name: str,
    exam_title: str,
    subject: str,
    score: float,
    total: float,
    percentage: float,
    grade: str,
    correct: int,
    wrong: int,
    unattempted: int,
    topic_performance: Dict[str, Any] = None,
) -> Dict[str, Any]:
    """
    Generate personalized AI feedback for a student's exam result.

    Args:
        student_name: Student's full name
        exam_title: Name of the exam
        subject: Subject name
        score: Marks obtained
        total: Total marks
        percentage: Percentage scored
        grade: Letter grade (A+, A, B+, etc.)
        correct: Number of correct answers
        wrong: Number of wrong answers
        unattempted: Number of unattempted questions
        topic_performance: Optional dict of topic-wise scores

    Returns:
        Dict with feedback, strengths, weaknesses, recommendations, study plan
    """
    performance_level = (
        "excellent" if percentage >= 80
        else "good" if percentage >= 60
        else "average" if percentage >= 40
        else "needs improvement"
    )

    topic_info = ""
    if topic_performance:
        topic_info = f"\nTopic-wise performance: {topic_performance}"

    user_prompt = f"""Generate personalized academic feedback:

Student: {student_name}
Exam: {exam_title}
Subject: {subject}
Score: {score}/{total} ({percentage}%)
Grade: {grade}
Performance Level: {performance_level}
Correct Answers: {correct}
Wrong Answers: {wrong}
Unattempted: {unattempted}
{topic_info}

Provide:
1. Overall feedback (2-3 paragraphs, encouraging yet honest)
2. 3-4 specific strengths observed
3. 2-3 areas needing improvement
4. 3-4 actionable study recommendations
5. Topic-wise analysis if data available
6. A concrete 2-week study plan
7. A motivational message

Be specific, actionable, and encouraging. Tailor to the student's actual performance.
Return ONLY valid JSON."""

    response = chat_completion(
        messages=[
            {"role": "system", "content": FEEDBACK_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
        max_tokens=2000,
    )

    feedback = extract_json_from_response(response)
    logger.info(f"Generated personalized feedback for student={student_name} exam={exam_title}")
    return feedback
