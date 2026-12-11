from pydantic import BaseModel, Field, EmailStr
from datetime import date
from backend.app.modules.enums.db import StudentStatus, ProfessorStatus
from typing import Optional
from .base import PersonBase, TimestampRead, SoftDeleteRead
from .short import GradeShort, GroupShort, SubjectShort


class PersonPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=64)
    patronymic: Optional[str] = Field(default=None, max_length=64)
    surname: Optional[str] = Field(default=None, min_length=1, max_length=64)
    birthday: Optional[date] = Field(default=None)
    email: Optional[EmailStr] = Field(default=None)


class PersonPut(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    patronymic: str = Field(max_length=64)
    surname: str = Field(min_length=1, max_length=64)
    birthday: date
    email: EmailStr


# _________________________Student_________________________


class StudentCreate(PersonBase):
    status: StudentStatus
    group_id: Optional[int] | None = Field(default=None, gt=0)


class StudentRead(PersonBase, TimestampRead, SoftDeleteRead):
    id: int
    status: StudentStatus
    group_id: Optional[int]


class StudentPatch(PersonPatch):
    status: Optional[StudentStatus] = Field(default=None)
    group_id: Optional[int] = Field(default=None, gt=0)


class StudentPut(PersonPut):
    group_id: int = Field(gt=0)
    status: StudentStatus


class StudentDetail(StudentRead):
    group: GroupShort | None
    subjects: list[SubjectShort]
    grades: list[GradeShort]


# _________________________Professor_________________________


class ProfessorCreate(PersonBase):
    status: ProfessorStatus


class ProfessorRead(PersonBase, TimestampRead, SoftDeleteRead):
    id: int
    status: ProfessorStatus


class ProfessorPatch(PersonPatch):
    status: Optional[ProfessorStatus] = Field(default=None)


class ProfessorPut(PersonPut):
    status: ProfessorStatus


class ProfessorDetail(ProfessorRead):
    subjects: list[SubjectShort]
