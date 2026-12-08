from pydantic import BaseModel, Field, field_validator

from typing import Optional
from .base import TimestampRead, SoftDeleteRead


class SubjectHours(BaseModel):
    hours_per_semester: int

    @field_validator("hours_per_semester")
    def hours_must_be_positive(cls, v: int) -> Optional[int]:
        if v < 0:
            raise ValueError("Hours must be positive")
        return v


class SubjectCreate(SubjectHours):
    name: str = Field(max_length=255)
    professor_id: int


class SubjectRead(TimestampRead, SoftDeleteRead, BaseModel):
    id: int
    name: str
    hours_per_semester: int
    professor_id: int
    professor: str
    students: list


class SubjectPatch(BaseModel):
    name: Optional[str] = Field(default=None, max_length=255)
    professor_id: Optional[int] = Field(default=None)
    hours_per_semester: Optional[int]

    @field_validator("hours_per_semester")
    def hours_must_be_positive(cls, v: int) -> Optional[int]:
        if v is None:
            return v
        if v < 0:
            raise ValueError("Hours must be positive")
        return v


class SubjectPut(SubjectHours):
    name: str = Field(max_length=255)
    professor_id: int
