from fastapi import APIRouter, status

from ...modules.db.database import SessionDep
from ..schemas.models import (

)
from ...service import people as people_service
from ...modules.enums.people import PersonCodeEnum

router = APIRouter()


@router.post("/subject", response_model=SubjectRead, status_code=status.HTTP_201_CREATED)
async def create_subject(student: SubjectCreate, session: SessionDep):
    # return await people_service.create_person(student, session)
    pass


@router.get("/subject/{id}", response_model=SubjectRead)
async def get_subject(id: int, session: SessionDep):
    # return await people_service.get_person(id, PersonCodeEnum.STUDENT, session)
    pass


@router.patch("/subject/{id}", response_model=SubjectRead)
async def patch_subject(id: int, st_data: SubjectPatch, session: SessionDep):
    # return await people_service.patch_person(id, st_data, session)
    pass


@router.put("/subject/{id}", response_model=SubjectRead)
async def put_subject(id: int, st_in: SubjectPut, session: SessionDep):
    # return await people_service.put_person(id, st_in, session)
    pass


@router.delete("/subject/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subject(id: int, session: SessionDep, soft: bool = True):
    # return await people_service.delete_person(id, PersonCodeEnum.STUDENT, soft, session)
    pass
