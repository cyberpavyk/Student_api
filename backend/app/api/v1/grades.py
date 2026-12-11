from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep
from ..schemas.grades import (
    GradeCreate,
    GradePut,
    GradePatch,
    GradeRead,
    GradeDetail,
)

from ...service import grades as grade_service

router = APIRouter()


@router.post("/grade", response_model=GradeRead, status_code=status.HTTP_201_CREATED)
async def create_grade(grade: GradeCreate, session: SessionDep):
    return await grade_service.create_grade(grade, session)


@router.get("/grade/{id}", response_model=GradeRead)
async def get_grade(id: int, session: SessionDep, include_deleted: bool = False):
    return await grade_service.get_grade(id, include_deleted, session)


@router.get("/grade/{id}/detail", response_model=GradeDetail)
async def get_grade_detail(id: int, session: SessionDep, include_deleted: bool = False):
    return await grade_service.get_grade(id, include_deleted, session, detailed=True)


@router.patch("/grade/{id}", response_model=GradeRead)
async def patch_grade(id: int, grade_data: GradePatch, session: SessionDep):
    return await grade_service.update_grade(id, grade_data, session, exclude=True)


@router.put("/grade/{id}", response_model=GradeRead)
async def put_grade(id: int, grade_data: GradePut, session: SessionDep):
    return await grade_service.update_grade(id, grade_data, session, exclude=False)


@router.delete("/grade/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_grade(id: int, session: SessionDep, soft: bool = True):
    return await grade_service.delete_grade(id, soft, session)
