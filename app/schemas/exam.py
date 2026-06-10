"""Exam schemas — create, update, response."""

from pydantic import BaseModel, field_validator
from typing import Optional, List
from datetime import datetime
from app.models.exam import ExamStatus


class ExamCreate(BaseModel):
    title: str
    description: Optional[str] = None
    subject_id: int
    start_datetime: datetime
    end_datetime: datetime
    duration_minutes: int = 60
    total_marks: float = 100.0
    passing_marks: float = 40.0
    negative_marking: bool = False
    negative_marks_per_q: float = 0.25
    shuffle_questions: bool = True
    shuffle_options: bool = True
    allow_review: bool = True
    tab_switch_limit: int = 3
    fullscreen_required: bool = True
    webcam_required: bool = False
    instructions: Optional[str] = None

    @field_validator("title")
    @classmethod
    def validate_title(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 5:
            raise ValueError("Exam title must be at least 5 characters.")
        return v

    @field_validator("duration_minutes")
    @classmethod
    def validate_duration(cls, v: int) -> int:
        if v < 5 or v > 480:
            raise ValueError("Duration must be between 5 and 480 minutes.")
        return v


class ExamUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    start_datetime: Optional[datetime] = None
    end_datetime: Optional[datetime] = None
    duration_minutes: Optional[int] = None
    total_marks: Optional[float] = None
    passing_marks: Optional[float] = None
    negative_marking: Optional[bool] = None
    negative_marks_per_q: Optional[float] = None
    shuffle_questions: Optional[bool] = None
    shuffle_options: Optional[bool] = None
    allow_review: Optional[bool] = None
    tab_switch_limit: Optional[int] = None
    fullscreen_required: Optional[bool] = None
    instructions: Optional[str] = None
    status: Optional[ExamStatus] = None


class ExamResponse(BaseModel):
    id: int
    title: str
    description: Optional[str]
    subject_id: int
    created_by: int
    start_datetime: datetime
    end_datetime: datetime
    duration_minutes: int
    total_marks: float
    passing_marks: float
    total_questions: int
    mcq_count: int
    subjective_count: int
    negative_marking: bool
    shuffle_questions: bool
    shuffle_options: bool
    status: str
    instructions: Optional[str]
    created_at: datetime

    model_config = {"from_attributes": True}


class AddQuestionsToExam(BaseModel):
    question_ids: List[int]


class QuestionBankCreate(BaseModel):
    subject_id: int
    question_text: str
    question_type: str = "mcq"
    difficulty: str = "medium"
    marks: float = 1.0
    option_a: Optional[str] = None
    option_b: Optional[str] = None
    option_c: Optional[str] = None
    option_d: Optional[str] = None
    correct_option: Optional[str] = None
    model_answer: Optional[str] = None
    keywords: Optional[str] = None
    topic: Optional[str] = None

    @field_validator("question_text")
    @classmethod
    def validate_question(cls, v: str) -> str:
        if len(v.strip()) < 10:
            raise ValueError("Question text must be at least 10 characters.")
        return v.strip()


class QuestionResponse(BaseModel):
    id: int
    subject_id: int
    question_text: str
    question_type: str
    difficulty: str
    marks: float
    option_a: Optional[str]
    option_b: Optional[str]
    option_c: Optional[str]
    option_d: Optional[str]
    correct_option: Optional[str]
    model_answer: Optional[str]
    topic: Optional[str]
    is_ai_generated: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class AIGenerateRequest(BaseModel):
    subject_id: int
    topic: str
    question_type: str = "mcq"
    difficulty: str = "medium"
    count: int = 5
    marks_per_question: float = 1.0

    @field_validator("count")
    @classmethod
    def validate_count(cls, v: int) -> int:
        if v < 1 or v > 20:
            raise ValueError("Count must be between 1 and 20.")
        return v
