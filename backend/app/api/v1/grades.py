from fastapi import APIRouter, status

from ...modules.db.database import SessionDep
from ..schemas.models import (

)
from ...service import people as people_service
from ...modules.enums.people import PersonCodeEnum

router = APIRouter()


@router.post("/grade", response_model=GradeRead, status_code=status.HTTP_201_CREATED)
async def create_grade(student: GradeCreate, session: SessionDep):
    # return await people_service.create_person(student, session)
    pass


@router.get("/grade/{id}", response_model=GradeRead)
async def get_grade(id: int, session: SessionDep):
    # return await people_service.get_person(id, PersonCodeEnum.STUDENT, session)
    pass


@router.patch("/grade/{id}", response_model=GradeRead)
async def patch_grade(id: int, st_data: GradePatch, session: SessionDep):
    # return await people_service.patch_person(id, st_data, session)
    pass


@router.put("/grade/{id}", response_model=GradeRead)
async def put_grade(id: int, st_in: GradePut, session: SessionDep):
    # return await people_service.put_person(id, st_in, session)
    pass


@router.delete("/grade/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_grade(id: int, session: SessionDep, soft: bool = True):
    # return await people_service.delete_person(id, PersonCodeEnum.STUDENT, soft, session)
    pass
