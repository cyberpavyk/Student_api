from fastapi import APIRouter, status

from ...db.database import SessionDep
from ..schemas.models import (
    StudentRead,
    StudentCreate,
    ProfessorCreate,
    ProfessorRead,
    StudentPatch,
    StudentPut,
    ProfessorPatch,
    ProfessorPut,
)
from ...service import people as people_service

from ...modules.enums.people import PersonCodeEnum

router = APIRouter()

# _________________________Student_________________________
# перенести позже поля апи на student и professor чтобы
# были отдельные папки но общий сервис


@router.post(
    "/student", response_model=StudentRead, status_code=status.HTTP_201_CREATED
)
async def create_student(student: StudentCreate, session: SessionDep):
    return await people_service.create_person(student, session)


@router.get("/student/{id}", response_model=StudentRead)
async def get_student(id: int, session: SessionDep):
    return await people_service.get_person(id, PersonCodeEnum.STUDENT, session)


@router.patch("/student/{id}", response_model=StudentRead)
async def patch_student(id: int, st_data: StudentPatch, session: SessionDep):
    return await people_service.patch_person(id, st_data, session)


@router.put("/student/{id}", response_model=StudentRead)
async def put_student(id: int, st_in: StudentPut, session: SessionDep):
    pass


@router.delete("/student/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(id: int, session: SessionDep, soft: bool = True):
    pass


# _________________________Professor_________________________


@router.post(
    "/professor", response_model=ProfessorRead, status_code=status.HTTP_201_CREATED
)
async def create_profesor(professor: ProfessorCreate, session: SessionDep):
    return await people_service.create_person(professor, session)


@router.get("/professor/{id}", response_model=ProfessorRead)
async def get_professor(id: int, session: SessionDep):
    return await people_service.get_person(id, PersonCodeEnum.PROFESSOR, session)


@router.patch("/professor/{id}", response_model=ProfessorRead)
async def patch_professor(id: int, pf_data: ProfessorPatch, session: SessionDep):
    return await people_service.patch_person(id, pf_data, session)


@router.put("/student/{id}", response_model=ProfessorRead)
async def put_professor(id: int, st_in: ProfessorPut, session: SessionDep):
    pass


@router.delete("/professor/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_professor(id: int, session: SessionDep, soft: bool = True):
    pass
