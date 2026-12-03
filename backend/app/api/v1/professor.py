from fastapi import APIRouter, status

from ...modules.db.database import SessionDep
from ..schemas.models import (
    ProfessorCreate,
    ProfessorRead,
    ProfessorPatch,
    ProfessorPut,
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
async def get_professor(id: int, session: SessionDep):
    return await people_service.get_person(id, PersonCodeEnum.PROFESSOR, session)


@router.patch("/professor/{id}", response_model=ProfessorRead)
async def patch_professor(id: int, pf_data: ProfessorPatch, session: SessionDep):
    return await people_service.patch_person(id, pf_data, session)


@router.put("/professor/{id}", response_model=ProfessorRead)
async def put_professor(id: int, pr_in: ProfessorPut, session: SessionDep):
    return await people_service.put_person(id, pr_in, session)


@router.delete("/professor/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_professor(id: int, session: SessionDep, soft: bool = True):
    return await people_service.delete_person(
        id, PersonCodeEnum.PROFESSOR, soft, session
    )
