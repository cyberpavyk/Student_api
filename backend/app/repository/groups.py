from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload, joinedload


from ..modules.db.models import Group

from ..modules.types_defs.objects import GroupTypeUpdate
from . import base as base_repo


async def is_group_exists(
    session: AsyncSession,
    model: type[Group],
    name: str,
) -> bool:
    return await base_repo.exists(session, model, include_deleted=True, name=name)


async def create_group(session: AsyncSession, data: dict):
    return await base_repo.create(session, Group, data)


async def get_group(
    id: int,
    session: AsyncSession,
    include_deleted: bool = False,
    detailed: bool = False,
) -> Group | None:
    options = (
        (
            joinedload(Group.faculty),
            selectinload(Group.students),
        )
        if detailed
        else ()
    )
    return await base_repo.get_by_id(
        session,
        Group,
        id,
        include_deleted=include_deleted,
        options=options,
    )


async def update_group(
    id: int, model: GroupTypeUpdate, exclude_unset: bool, session: AsyncSession
) -> Group | None:
    return await base_repo.update(
        session, Group, id, data=model.model_dump(exclude_unset=exclude_unset)
    )


async def delete_group(id: int, soft: bool, session: AsyncSession) -> bool:
    return await base_repo.delete(
        session,
        Group,
        id,
        soft=soft,
    )
