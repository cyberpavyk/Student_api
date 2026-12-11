from pydantic import BaseModel, Field

from typing import Optional
from .base import TimestampRead, SoftDeleteRead

from .short import ProfessorShort, StudentShort


class SubjectCreate(BaseModel):
    name: str = Field(max_length=255)
    hours_per_semester: int = Field(gt=0)
    professor_id: int


class SubjectRead(TimestampRead, SoftDeleteRead):
    id: int
    name: str
    hours_per_semester: int
    professor_id: int


class SubjectDetail(SubjectRead):
    professor: ProfessorShort
    students: list[StudentShort]


class SubjectPatch(BaseModel):
    name: Optional[str] = Field(default=None, max_length=255)
    hours_per_semester: Optional[int] = Field(default=None, gt=0)
    professor_id: Optional[int] = Field(default=None, gt=0)


class SubjectPut(BaseModel):
    name: str = Field(max_length=255)
    hours_per_semester: int = Field(gt=0)
    professor_id: int = Field(gt=0)
