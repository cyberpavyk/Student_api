from pydantic import BaseModel, Field
from datetime import date

# from datetime import datetime, date
from typing import Optional
from .base import TimestampRead, SoftDeleteRead
from .short import StudentShort, SubjectShort


class GradeCreate(BaseModel):
    value: int = Field(ge=1, le=5)
    graded_at: Optional[date] = None
    student_id: int = Field(gt=0)
    subject_id: int = Field(gt=0)


class GradeRead(TimestampRead, SoftDeleteRead):
    id: int
    value: int
    graded_at: date
    student_id: int
    subject_id: int


class GradeDetail(GradeRead):
    student: StudentShort
    subject: SubjectShort


class GradePatch(BaseModel):
    value: Optional[int] = Field(default=None, ge=1, le=5)
    graded_at: Optional[date] = None


class GradePut(BaseModel):
    value: int = Field(ge=1, le=5)
    graded_at: date
