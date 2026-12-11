from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep

from ..schemas.people import (
    StudentRead,
    StudentCreate,
    StudentPut,
    StudentPatch,
    StudentDetail,
)
from ...service import people as people_service
from ...modules.enums.people import PersonCodeEnum

router = APIRouter()
# добавить уникальность email.
# на группу при использовании методов put и patch и протестить при использовании
# добавить вместо <built in func id> правильное отражение при ошибках


@router.post(
    "/student", response_model=StudentRead, status_code=status.HTTP_201_CREATED
)
async def create_student(student: StudentCreate, session: SessionDep):
    return await people_service.create_person(student, session)


@router.get("/student/{id}", response_model=StudentRead)
async def get_student(
    id: int,
    session: SessionDep,
    include_deleted: bool = False,
):
    return await people_service.get_person(
        id,
        PersonCodeEnum.STUDENT,
        session,
        include_deleted,
    )


@router.get("/student/detail/{id}", response_model=StudentDetail)
async def get_detailed_student(
    id: int,
    session: SessionDep,
    include_deleted: bool = False,
):
    return await people_service.get_person(
        id,
        PersonCodeEnum.STUDENT,
        session,
        include_deleted,
        detailed=True,
    )


@router.patch("/student/{id}", response_model=StudentRead)
async def patch_student(id: int, st_data: StudentPatch, session: SessionDep):
    return await people_service.update_person(id, st_data, session)


@router.put("/student/{id}", response_model=StudentRead)
async def put_student(id: int, st_in: StudentPut, session: SessionDep):
    return await people_service.update_person(id, st_in, session)


@router.delete("/student/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(id: int, session: SessionDep, soft: bool = True):
    return await people_service.delete_person(id, PersonCodeEnum.STUDENT, soft, session)
