from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep

from ..schemas.subjects import (
    SubjectCreate,
    SubjectPatch,
    SubjectRead,
    SubjectPut,
    SubjectDetail,
)

from ...service import subjects as objects_service

router = APIRouter()


@router.post(
    "/subject",
    response_model=SubjectRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_subject(subject: SubjectCreate, session: SessionDep):
    return await objects_service.create_subject(subject, session)


@router.get("/subject/{id}", response_model=SubjectRead)
async def get_subject(id: int, session: SessionDep, include_deleted: bool = False):
    return await objects_service.get_subject(id, include_deleted, session)


@router.get("/subject/detail/{id}", response_model=SubjectDetail)
async def get_detailed_subject(
    id: int,
    session: SessionDep,
    include_deleted: bool = False,
):
    return await objects_service.get_subject(
        id, include_deleted, session, detailed=True
    )


@router.patch("/subject/{id}", response_model=SubjectRead)
async def patch_subject(id: int, st_data: SubjectPatch, session: SessionDep):
    return await objects_service.update_subject(id, st_data, session)


@router.put("/subject/{id}", response_model=SubjectRead)
async def put_subject(id: int, st_in: SubjectPut, session: SessionDep):
    return await objects_service.update_subject(id, st_in, session)


@router.delete("/subject/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subject(id: int, session: SessionDep, soft: bool = True):
    return await objects_service.delete_subject(id, soft, session)
