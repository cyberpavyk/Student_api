from pydantic import BaseModel, ConfigDict, Field, EmailStr
from datetime import datetime, date
from backend.app.modules.enums.db import StudentStatus, ProfessorStatus
from typing import Optional

# _________________________Service_________________________
# мейби разделить на base и people и objects


class PersonBase(BaseModel):
    name: str = Field(max_length=64)
    surname: str = Field(max_length=64)
    patronymic: str | None = Field(default=None, max_length=64)
    username: str = Field(max_length=64)
    birthday: date
    email: EmailStr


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


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TimestampRead(ORMModel):
    created_at: datetime
    updated_at: datetime


class SoftDeleteRead(ORMModel):
    is_deleted: bool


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


# class ORMModel(BaseModel):
#     model_config = ConfigDict(from_attributes=True)


# class PersonUpdate(BaseModel):

#     name: Optional[str] = Field(default=None, min_length=1, max_length=64)
#     surname: Optional[str] = Field(default=None, min_length=1, max_length=64)
#     patronymic: Optional[str] = Field(default=None, max_length=64)


# # Faculty
# class FacultyBase(BaseModel):
#     name: str = Field(min_length=1, max_length=128)


# class FacultyCreate(FacultyBase):
#     pass


# class FacultyRead(FacultyBase, TimestampRead):
#     id: int


# # Group
# class GroupBase(BaseModel):
#     name: str = Field(min_length=1, max_length=64)
#     faculty_id: int


# class GroupCreate(GroupBase):
#     pass


# class GroupUpdate(BaseModel):
#     name: Optional[str] = Field(default=None, min_length=1, max_length=64)
#     faculty_id: Optional[int]


# class GroupRead(GroupBase, TimestampRead):
#     id: int


# Student
# class StudentCreate(PersonBase):
#     status: UserStatus
#     group_id: Optional[int] = None


# # class StudentUpdate(PersonUpdate):
# #     status = Optional[UserStatus] = None


# class StudentRead(PersonBase, TimestampRead):
#     id: int
#     status: UserStatus
#     group_id: Optional[int]


# # Professor
# class ProfessorCreate(PersonBase):
#     status: ProfessorStatus


# class ProfessorUpdate(PersonUpdate):
#     status: Optional[ProfessorStatus] = None


# class ProfessorRead(PersonBase, TimestampRead):
#     id: int
#     status: ProfessorStatus


# # Subject
# class SubjectBase(BaseModel):
#     name: str = Field(min_length=1, max_length=256)
#     hours_per_semester: Annotated[int, Field(gt=0)]
#     professor_id: int


# class SubjectRead(SubjectBase, TimestampRead):
#     id: int


# # Grade
# class GradBase(BaseModel):
#     value: Annotated[int, Field(ge=1, le=5)]
#     gradet_at: date


# class GradeRead(GradBase, TimestampRead):
#     id: int


# # Connection
# class StudentsWithGrades(StudentRead):
#     grades: list[GradeRead]


# class GroupWithStudents(GroupRead):
#     students: list[StudentRead]


# class SubjectWithStudents(SubjectRead):
#     students: list[StudentRead]
