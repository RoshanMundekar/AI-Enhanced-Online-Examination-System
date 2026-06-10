"""Course and Subject schemas."""

from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime


class CourseCreate(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    duration_years: int = 2

    @field_validator("code")
    @classmethod
    def uppercase_code(cls, v: str) -> str:
        return v.strip().upper()

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if len(v.strip()) < 3:
            raise ValueError("Course name must be at least 3 characters.")
        return v.strip()


class CourseUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    duration_years: Optional[int] = None
    is_active: Optional[bool] = None


class CourseResponse(BaseModel):
    id: int
    name: str
    code: str
    description: Optional[str]
    duration_years: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}


class SubjectCreate(BaseModel):
    name: str
    code: str
    description: Optional[str] = None
    course_id: int
    semester: int = 1
    credits: int = 4

    @field_validator("code")
    @classmethod
    def uppercase_code(cls, v: str) -> str:
        return v.strip().upper()


class SubjectUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    semester: Optional[int] = None
    credits: Optional[int] = None
    is_active: Optional[bool] = None


class SubjectResponse(BaseModel):
    id: int
    name: str
    code: str
    description: Optional[str]
    course_id: int
    semester: int
    credits: int
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
