from .base import ORMModel
from datetime import date


class FacultyShort(ORMModel):
    id: int
    name: str


class GroupShort(ORMModel):
    id: int
    name: str
    faculty_id: int


class StudentShort(ORMModel):
    id: int
    username: str
    name: str
    surname: str


class ProfessorShort(ORMModel):
    id: int
    username: str
    name: str
    surname: str


class SubjectShort(ORMModel):
    id: int
    name: str
    hours_per_semester: int


class GradeShort(ORMModel):
    id: int
    value: int
    gradet_at: date
