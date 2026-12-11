from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload


from ..modules.db.models import Faculty

from ..modules.types_defs.objects import FacultyTypeUpdate
from . import base as base_repo


async def is_faculty_exists(
    session: AsyncSession,
    model: type[Faculty],
    name: str,
) -> bool:
    return await base_repo.exists(session, model, include_deleted=True, name=name)


async def create_faculty(session: AsyncSession, data: dict):
    return await base_repo.create(session, Faculty, data)


async def get_faculty(
    id: int,
    session: AsyncSession,
    include_deleted: bool = False,
    detailed: bool = False,
) -> Faculty | None:
    options = (selectinload(Faculty.groups),) if detailed else ()
    return await base_repo.get_by_id(
        session,
        Faculty,
        id,
        include_deleted=include_deleted,
        options=options,
    )


async def update_faculty(
    id: int, model: FacultyTypeUpdate, exclude_unset: bool, session: AsyncSession
) -> Faculty | None:
    return await base_repo.update(
        session, Faculty, id, data=model.model_dump(exclude_unset=exclude_unset)
    )


async def delete_faculty(id: int, soft: bool, session: AsyncSession) -> bool:
    return await base_repo.delete(
        session,
        Faculty,
        id,
        soft=soft,
    )
