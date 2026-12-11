from fastapi import APIRouter, status

from ...modules.types_defs.base import SessionDep
from ..schemas.groups import GroupCreate, GroupPatch, GroupPut, GroupRead, GroupDetail

# from ...service import people as people_service
# from ...modules.enums.people import PersonCodeEnum
from ...service import groups as groups_service

router = APIRouter()


@router.post("/group", response_model=GroupRead, status_code=status.HTTP_201_CREATED)
async def create_group(group: GroupCreate, session: SessionDep):
    return await groups_service.create_group(group, session)


@router.get("/group/{id}", response_model=GroupRead)
async def get_group(id: int, session: SessionDep, include_deleted: bool = False):
    return await groups_service.get_group(id, include_deleted, session)


@router.get("/group/detail/{id}", response_model=GroupDetail)
async def get_detailed_group(
    id: int, session: SessionDep, include_deleted: bool = False
):
    return await groups_service.get_group(id, include_deleted, session, detailed=True)


@router.patch("/group/{id}", response_model=GroupRead)
async def patch_group(id: int, st_data: GroupPatch, session: SessionDep):
    return await groups_service.update_group(id, st_data, session, exclude=True)


@router.put("/group/{id}", response_model=GroupRead)
async def put_group(id: int, st_in: GroupPut, session: SessionDep):
    return await groups_service.update_group(id, st_in, session)


@router.delete("/group/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_group(id: int, session: SessionDep, soft: bool = True):
    return await groups_service.delete_group(id, soft, session)
