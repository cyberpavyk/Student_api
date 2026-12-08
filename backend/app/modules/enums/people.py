from enum import Enum
from ..db.models import Student, Professor


class PersonCodeEnum(Enum):
    STUDENT = Student
    PROFESSOR = Professor
