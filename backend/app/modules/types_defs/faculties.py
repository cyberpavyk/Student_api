# from typing import Final
# from ...api.schemas.faculties import (
#     FacultyCreate
# )

# from ...modules.db.models import Student, Professor

# PersonTypeCreate = StudentCreate | ProfessorCreate
# PersonTypePatch = StudentPatch | ProfessorPatch
# PersonTypePut = StudentPut | ProfessorPut
# PersonType = Student | Professor
# PersonTypeUpdate = StudentPut | ProfessorPut | StudentPatch | ProfessorPatch
# PesonSchemas = (
#     StudentCreate
#     | ProfessorCreate
#     | StudentPut
#     | ProfessorPut
#     | StudentPatch
#     | ProfessorPatch
# )


# Converter: Final[dict[type[PesonSchemas], type[PersonType]]] = {
#     StudentPatch: Student,
#     StudentPut: Student,
#     StudentCreate: Student,
#     ProfessorPut: Professor,
#     ProfessorPatch: Professor,
#     ProfessorCreate: Professor,
# }

# PutOrPatch = {
#     StudentPatch: True,
#     StudentPut: False,
#     ProfessorPatch: True,
#     ProfessorPut: False,
# }
