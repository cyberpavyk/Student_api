from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep
from ..schemas.people import (
    ProfessorCreate,
    ProfessorRead,
    ProfessorPatch,
    ProfessorPut,
    ProfessorDetail,
)
from ...service import people as people_service

from ...modules.enums.people import PersonCodeEnum

router = APIRouter()


@router.post(
    "/professor", response_model=ProfessorRead, status_code=status.HTTP_201_CREATED
)
async def create_profesor(professor: ProfessorCreate, session: SessionDep):
    return await people_service.create_person(professor, session)


@router.get("/professor/{id}", response_model=ProfessorRead)
async def get_professor(id: int, session: SessionDep, include_deleted: bool = False):
    return await people_service.get_person(
        id,
        PersonCodeEnum.PROFESSOR,
        session,
        include_deleted,
    )


@router.get("/professor/detail/{id}", response_model=ProfessorDetail)
async def get_detailed_professor(
    id: int,
    session: SessionDep,
    include_deleted: bool = False,
):
    return await people_service.get_person(
        id,
        PersonCodeEnum.PROFESSOR,
        session,
        include_deleted,
        detailed=True,
    )


@router.patch("/professor/{id}", response_model=ProfessorRead)
async def patch_professor(id: int, prof_data: ProfessorPatch, session: SessionDep):
    return await people_service.update_person(
        id=id, person_data=prof_data, session=session
    )


@router.put("/professor/{id}", response_model=ProfessorRead)
async def put_professor(id: int, prof_data: ProfessorPut, session: SessionDep):
    return await people_service.update_person(
        id=id, person_data=prof_data, session=session
    )


@router.delete("/professor/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_professor(id: int, session: SessionDep, soft: bool = True):
    return await people_service.delete_person(
        id, PersonCodeEnum.PROFESSOR, soft, session
    )
