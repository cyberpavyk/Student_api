from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload

from ..modules.db.models import Grade, Student, Subject
from ..modules.types_defs.objects import GradeTypeUpdate
from . import base as base_repo


async def is_student_exists(session: AsyncSession, student_id: int) -> bool:
    return await base_repo.exists(
        session, Student, include_deleted=False, id=student_id
    )


async def is_subject_exists(session: AsyncSession, subject_id: int) -> bool:
    return await base_repo.exists(
        session, Subject, include_deleted=False, id=subject_id
    )


async def create_grade(session: AsyncSession, data: dict) -> Grade:
    return await base_repo.create(session, Grade, data)


async def get_grade(
    id: int,
    session: AsyncSession,
    include_deleted: bool = False,
    detailed: bool = False,
) -> Grade | None:
    options = (joinedload(Grade.student), joinedload(Grade.subject)) if detailed else ()
    return await base_repo.get_by_id(
        session, Grade, id, include_deleted=include_deleted, options=options
    )


async def update_grade(
    id: int, model: GradeTypeUpdate, exclude_unset: bool, session: AsyncSession
) -> Grade | None:
    return await base_repo.update(
        session, Grade, id, data=model.model_dump(exclude_unset=exclude_unset)
    )


async def delete_grade(id: int, soft: bool, session: AsyncSession) -> bool:
    return await base_repo.delete(session, Grade, id, soft=soft)
