from fastapi import APIRouter, status

from ...modules.db.database import SessionDep
from ..schemas.models import (

)
from ...service import people as people_service
from ...modules.enums.people import PersonCodeEnum

router = APIRouter()


@router.post("/faculty", response_model=FacultyRead, status_code=status.HTTP_201_CREATED)
async def create_faculty(student: FacultyCreate, session: SessionDep):
    # return await people_service.create_person(student, session)
    pass


@router.get("/faculty/{id}", response_model=FacultyRead)
async def get_faculty(id: int, session: SessionDep):
    # return await people_service.get_person(id, PersonCodeEnum.STUDENT, session)
    pass


@router.patch("/faculty/{id}", response_model=FacultyRead)
async def patch_faculty(id: int, st_data: FacultyPatch, session: SessionDep):
    # return await people_service.patch_person(id, st_data, session)
    pass


@router.put("/faculty/{id}", response_model=FacultyRead)
async def put_faculty(id: int, st_in: FacultyPut, session: SessionDep):
    # return await people_service.put_person(id, st_in, session)
    pass


@router.delete("/faculty/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_faculty(id: int, session: SessionDep, soft: bool = True):
    # return await people_service.delete_person(id, PersonCodeEnum.STUDENT, soft, session)
    pass
