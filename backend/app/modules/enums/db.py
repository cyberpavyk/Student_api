from enum import Enum


class StudentStatus(Enum):
    ACTIVE = "active"
    EXPELLED = "expelled"
    IN_ACADEMIC_LEAVE = "in_academic_leave"


class ProfessorStatus(Enum):
    ACTIVE = "active"
    EXPELLED = "expelled"
    IN_ACADEMIC_LEAVE = "in_academic_leave"


class EntityName(str, Enum):
    students = "students"
    grades = "grades"
    faculties = "faculties"
    groups = "groups"
    professors = "professors"
    subject = "subjects"
