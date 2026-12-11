from ...api.schemas.people import (
    StudentCreate,
    ProfessorCreate,
    StudentPut,
    ProfessorPut,
    StudentPatch,
    ProfessorPatch,
)

from ...modules.db.models import Student, Professor

PersonTypeCreate = StudentCreate | ProfessorCreate
PersonTypePatch = StudentPatch | ProfessorPatch
PersonTypePut = StudentPut | ProfessorPut
PersonType = Student | Professor
PersonTypeUpdate = StudentPut | ProfessorPut | StudentPatch | ProfessorPatch
PersonSchemas = (
    StudentCreate
    | ProfessorCreate
    | StudentPut
    | ProfessorPut
    | StudentPatch
    | ProfessorPatch
)


Converter: dict[type[PersonSchemas], type[PersonType]] = {
    StudentPatch: Student,
    StudentPut: Student,
    StudentCreate: Student,
    ProfessorPut: Professor,
    ProfessorPatch: Professor,
    ProfessorCreate: Professor,
}

ConverterStr: dict[type[PersonSchemas], str] = {
    StudentPatch: "Student",
    StudentPut: "Student",
    StudentCreate: "Student",
    ProfessorPut: "Professor",
    ProfessorPatch: "Professor",
    ProfessorCreate: "Professor",
}

PutOrPatch = {
    StudentPatch: True,
    StudentPut: False,
    ProfessorPatch: True,
    ProfessorPut: False,
}
