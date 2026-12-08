from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep
from ..schemas.grades import GradeCreate, GradePut, GradePatch, GradeRead

# from ...service import people as people_service
# from ...modules.enums.people import PersonCodeEnum
from ...service import grades as gradeects_service

router = APIRouter()


@router.post("/grade", response_model=GradeRead, status_code=status.HTTP_201_CREATED)
async def create_grade(grade: GradeCreate, session: SessionDep):
    return await gradeects_service.create_grade(grade, session)


@router.get("/grade/{id}", response_model=GradeRead)
async def get_grade(id: int, session: SessionDep):
    return await gradeects_service.get_grade(id, "code", session)


@router.patch("/grade/{id}", response_model=GradeRead)
async def patch_grade(id: int, st_data: GradePatch, session: SessionDep):
    return await gradeects_service.update_grade(id, st_data, session)


@router.put("/grade/{id}", response_model=GradeRead)
async def put_grade(id: int, st_in: GradePut, session: SessionDep):
    return await gradeects_service.update_grade(id, st_in, session)


@router.delete("/grade/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_grade(id: int, session: SessionDep, soft: bool = True):
    return await gradeects_service.delete_grade(id, "", soft, session)
