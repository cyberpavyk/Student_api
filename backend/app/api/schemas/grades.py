from pydantic import BaseModel, field_validator
from datetime import date

# from datetime import datetime, date
from typing import Optional
from .base import TimestampRead, SoftDeleteRead


class GradeValue(BaseModel):
    value: int

    @field_validator("value")
    def value_between_one_and_five(cls, v: int) -> float:
        match v:
            case _ if v <= 0:
                raise ValueError("Amount must be positive or greater then 0")
            case _ if v > 5:
                raise ValueError("Amount must be between 1 and 5")
        return v


class GradeCreate(GradeValue):
    graded_at: Optional[date]
    student_id: int
    subject_id: int


class GradeRead(TimestampRead, SoftDeleteRead, BaseModel):
    id: int
    value: int
    graded_at: date
    student_id: int
    subject_id: int


class GradePatch(BaseModel):
    value: Optional[int]
    graded_at: Optional[date]

    @field_validator("value")
    def value_between_one_and_five(cls, v: Optional[int]) -> Optional[int]:
        if v is None:
            return v
        match v:
            case _ if v <= 0:
                raise ValueError("Amount must be positive or greater then 0")
            case _ if v > 5:
                raise ValueError("Amount must be between 1 and 5")
        return v


class GradePut(GradeValue):
    graded_at: date
