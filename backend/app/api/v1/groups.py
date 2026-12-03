from fastapi import APIRouter, status

from ...modules.db.database import SessionDep
from ..schemas.models import (

)
from ...service import people as people_service
from ...modules.enums.people import PersonCodeEnum

router = APIRouter()


@router.post("/group", response_model=GroupRead, status_code=status.HTTP_201_CREATED)
async def create_group(student: GroupCreate, session: SessionDep):
    # return await people_service.create_person(student, session)
    pass


@router.get("/group/{id}", response_model=GroupRead)
async def get_group(id: int, session: SessionDep):
    # return await people_service.get_person(id, PersonCodeEnum.STUDENT, session)
    pass


@router.patch("/group/{id}", response_model=GroupRead)
async def patch_group(id: int, st_data: GroupPatch, session: SessionDep):
    # return await people_service.patch_person(id, st_data, session)
    pass


@router.put("/group/{id}", response_model=GroupRead)
async def put_group(id: int, st_in: GroupPut, session: SessionDep):
    # return await people_service.put_person(id, st_in, session)
    pass


@router.delete("/group/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_group(id: int, session: SessionDep, soft: bool = True):
    # return await people_service.delete_person(id, PersonCodeEnum.STUDENT, soft, session)
    pass
