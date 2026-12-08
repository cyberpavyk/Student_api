from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep
from ..schemas.faculties import (
    FacultyRead,
    FacultyCreate,
    FacultyPatch,
    FacultyPut,
)

# from ...service import people as people_service
# from ...modules.enums.people import PersonCodeEnum
from ...service import faculties as faculties_service

router = APIRouter()


@router.post(
    "/faculty", response_model=FacultyRead, status_code=status.HTTP_201_CREATED
)
async def create_faculty(faculty: FacultyCreate, session: SessionDep):
    return await faculties_service.create_faculty(faculty, session)


@router.get("/faculty/{id}", response_model=FacultyRead)
async def get_faculty(id: int, session: SessionDep):
    return await faculties_service.get_faculty(id, "code", session)


@router.patch("/faculty/{id}", response_model=FacultyRead)
async def patch_faculty(id: int, st_data: FacultyPatch, session: SessionDep):
    return await faculties_service.update_faculty(id, st_data, session)


@router.put("/faculty/{id}", response_model=FacultyRead)
async def put_faculty(id: int, st_in: FacultyPut, session: SessionDep):
    return await faculties_service.update_faculty(id, st_in, session)


@router.delete("/faculty/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_faculty(id: int, session: SessionDep, soft: bool = True):
    return await faculties_service.delete_faculty(id, "", soft, session)
