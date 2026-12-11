from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload, joinedload


from ..modules.db.models import Subject

from ..modules.types_defs.objects import SubjectTypeUpdate
from . import base as base_repo


async def is_subject_exists(
    session: AsyncSession,
    model: type[Subject],
    name: str,
) -> bool:
    return await base_repo.exists(session, model, include_deleted=True, name=name)


async def create_subject(session: AsyncSession, data: dict):
    return await base_repo.create(session, Subject, data)


async def get_subject(
    id: int,
    session: AsyncSession,
    include_deleted: bool = False,
    detailed: bool = False,
) -> Subject | None:
    options = (
        (
            joinedload(Subject.professor),
            selectinload(Subject.students),
        )
        if detailed
        else ()
    )
    return await base_repo.get_by_id(
        session,
        Subject,
        id,
        include_deleted=include_deleted,
        options=options,
    )


async def update_subject(
    id: int, model: SubjectTypeUpdate, exclude_unset: bool, session: AsyncSession
) -> Subject | None:
    return await base_repo.update(
        session, Subject, id, data=model.model_dump(exclude_unset=exclude_unset)
    )


async def delete_subject(id: int, soft: bool, session: AsyncSession) -> bool:
    return await base_repo.delete(
        session,
        Subject,
        id,
        soft=soft,
    )
