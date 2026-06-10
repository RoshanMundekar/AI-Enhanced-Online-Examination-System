"""
AI Question Generator — uses Groq/Llama to generate MCQ and subjective questions.
Prompt engineering is carefully crafted for consistent, structured JSON output.
"""

from typing import List, Dict, Any
from app.ai_engine.groq_client import chat_completion, extract_json_from_response
import logging

logger = logging.getLogger(__name__)

# ── MCQ Generation ────────────────────────────────────────────────────────────

MCQ_SYSTEM_PROMPT = """You are an expert academic question paper setter for university-level examinations.
Your task is to generate high-quality Multiple Choice Questions (MCQs).

Rules:
- Each question must be clear, unambiguous, and academically appropriate.
- All 4 options must be plausible (no obviously wrong options).
- Only one option is correct.
- Questions must test conceptual understanding, not just memorization.
- Output ONLY valid JSON, no explanations.

Output format (JSON array):
[
  {
    "question_text": "...",
    "option_a": "...",
    "option_b": "...",
    "option_c": "...",
    "option_d": "...",
    "correct_option": "A|B|C|D",
    "topic": "...",
    "explanation": "Brief explanation of correct answer"
  }
]"""


def generate_mcq_questions(
    subject: str,
    topic: str,
    difficulty: str,
    count: int = 5,
) -> List[Dict[str, Any]]:
    """
    Generate MCQ questions using Groq AI.

    Args:
        subject: Subject name (e.g., "Data Structures and Algorithms")
        topic: Specific topic within the subject (e.g., "Binary Trees")
        difficulty: easy | medium | hard
        count: Number of questions to generate (1-20)

    Returns:
        List of question dicts with keys: question_text, option_a/b/c/d,
        correct_option, topic, explanation
    """
    difficulty_instruction = {
        "easy": "basic recall and understanding level",
        "medium": "application and analysis level",
        "hard": "synthesis, evaluation and advanced problem-solving level",
    }.get(difficulty, "medium level")

    user_prompt = f"""Generate {count} MCQ questions for the following:

Subject: {subject}
Topic: {topic}
Difficulty: {difficulty} ({difficulty_instruction})

Requirements:
- Questions should progressively cover different aspects of {topic}
- For {difficulty} difficulty, questions should be at {difficulty_instruction}
- All options must be related to the topic (no "None of the above" or "All of the above")
- Each question must have exactly one correct answer

Return ONLY a valid JSON array with {count} question objects."""

    response = chat_completion(
        messages=[
            {"role": "system", "content": MCQ_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.8,
        max_tokens=3000,
    )

    questions = extract_json_from_response(response)
    if not isinstance(questions, list):
        raise ValueError("AI did not return a list of questions.")

    # Validate and normalize each question
    validated = []
    for q in questions:
        if not all(k in q for k in ["question_text", "option_a", "option_b", "option_c", "option_d", "correct_option"]):
            logger.warning(f"Skipping malformed question: {q}")
            continue
        if q["correct_option"] not in ("A", "B", "C", "D"):
            logger.warning(f"Invalid correct_option: {q['correct_option']}, skipping")
            continue
        q["difficulty"] = difficulty
        q["topic"] = q.get("topic", topic)
        validated.append(q)

    logger.info(f"Generated {len(validated)} MCQ questions for topic='{topic}' difficulty='{difficulty}'")
    return validated[:count]


# ── Subjective Question Generation ───────────────────────────────────────────

SUBJECTIVE_SYSTEM_PROMPT = """You are an expert university professor creating subjective examination questions.
Your task is to generate thought-provoking subjective/descriptive questions.

Rules:
- Questions must require analytical thinking and detailed explanation.
- Include a model answer with key points.
- Include evaluation keywords that should appear in a good answer.
- Output ONLY valid JSON, no explanations.

Output format (JSON array):
[
  {
    "question_text": "...",
    "model_answer": "Comprehensive model answer...",
    "keywords": "keyword1, keyword2, keyword3, ...",
    "topic": "...",
    "expected_words": 150
  }
]"""


def generate_subjective_questions(
    subject: str,
    topic: str,
    difficulty: str,
    count: int = 3,
) -> List[Dict[str, Any]]:
    """Generate subjective/descriptive questions with model answers."""
    difficulty_map = {
        "easy": "descriptive, requiring 3-4 key concepts",
        "medium": "analytical, requiring comparison, analysis, or application",
        "hard": "critical thinking, requiring evaluation, synthesis or design",
    }

    user_prompt = f"""Generate {count} subjective questions for:

Subject: {subject}
Topic: {topic}
Difficulty: {difficulty} — {difficulty_map.get(difficulty, 'analytical')}

For each question, provide:
- A clear, specific question that requires a detailed written answer
- A comprehensive model answer covering all key points
- Important keywords that must be present in a good answer
- Estimated word count for a good answer

Return ONLY a valid JSON array with {count} objects."""

    response = chat_completion(
        messages=[
            {"role": "system", "content": SUBJECTIVE_SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
        max_tokens=4000,
    )

    questions = extract_json_from_response(response)
    if not isinstance(questions, list):
        raise ValueError("AI did not return a list.")

    for q in questions:
        q["difficulty"] = difficulty
        q["topic"] = q.get("topic", topic)

    logger.info(f"Generated {len(questions)} subjective questions for '{topic}'")
    return questions[:count]
