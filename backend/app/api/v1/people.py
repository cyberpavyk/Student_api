from fastapi import APIRouter, status, HTTPException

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
from ...db.models import Student, Professor

router = APIRouter()

# _________________________Student_________________________


@router.post(
    "/student",
    response_model=StudentRead,
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Student with this username already exsists"}},
)
async def create_student(student: StudentCreate, session: SessionDep):
    res = await people_service.create_person(student, session)
    if type(res) is not Student:
        raise HTTPException(status_code=400, detail=res)
    return res


@router.get("/student/{id}", response_model=StudentRead)
async def get_student(id: int, session: SessionDep):
    res = await people_service.get_person(id, PersonCodeEnum.STUDENT, session)
    if isinstance(res, dict) and "error" in res:
        raise HTTPException(status_code=404, detail=res)


@router.patch("/student/{id}", response_model=StudentRead)
async def patch_student(id: int, st_in: StudentPatch, session: SessionDep):
    return await people_service.patch_person(id, st_in, session)


@router.put("/student/{id}", response_model=StudentRead)
async def put_student(id: int, st_in: StudentPut, session: SessionDep):
    pass


@router.delete("/student/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_student(id: int, session: SessionDep, soft: bool = True):
    pass


# _________________________Professor_________________________


@router.post(
    "/professor",
    response_model=ProfessorRead,
    status_code=status.HTTP_201_CREATED,
    responses={409: {"description": "Professor with this username already exsists"}},
)
async def create_professor(professor: ProfessorCreate, session: SessionDep):
    res = await people_service.create_person(professor, session)
    if type(res) is not Professor:
        raise HTTPException(status_code=400, detail=res)
    return res


@router.get("/professor/{id}", response_model=ProfessorRead)
async def get_professor(id: int, session: SessionDep):
    res = await people_service.get_person(id, PersonCodeEnum.PROFESSOR, session)
    if isinstance(res, dict) and "error" in res:
        raise HTTPException(status_code=404, detail=res)


@router.patch("/professor/{id}", response_model=ProfessorRead)
async def patch_professor(id: int, st_in: ProfessorPatch, session: SessionDep):
    pass


@router.put("/professor/{id}", response_model=ProfessorRead)
async def put_professor(id: int, st_in: ProfessorPut, session: SessionDep):
    pass


@router.delete("/professor/delete", status_code=status.HTTP_204_NO_CONTENT)
async def delete_professor(id: int, session: SessionDep, soft: bool = True):
    pass
