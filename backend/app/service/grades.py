from sqlalchemy.ext.asyncio import AsyncSession

from ..api.schemas.grades import GradeCreate
from ..modules.db.models import Grade
from ..modules.types_defs.objects import GradeTypeUpdate
from ..api.exceptions.objects import ObjectNotFoundError
from ..repository import grades as grade_repository

# ___________________Get__Post___________________


async def create_grade(obj: GradeCreate, session: AsyncSession) -> Grade:
    if not await grade_repository.is_student_exists(session, obj.student_id):
        raise ObjectNotFoundError("Student", obj.student_id)
    if not await grade_repository.is_subject_exists(session, obj.subject_id):
        raise ObjectNotFoundError("Subject", obj.subject_id)

    # exclude_none: если graded_at не передан, сработает default из модели
    return await grade_repository.create_grade(
        session, data=obj.model_dump(exclude_none=True)
    )


async def get_grade(
    id: int,
    include_deleted: bool,
    session: AsyncSession,
    detailed: bool = False,
) -> Grade:
    grade = await grade_repository.get_grade(
        id, session, include_deleted=include_deleted, detailed=detailed
    )
    if not grade:
        raise ObjectNotFoundError("Grade", id)
    return grade


# ___________________Update___________________


async def update_grade(
    id: int,
    model: GradeTypeUpdate,
    session: AsyncSession,
    exclude: bool = False,
) -> Grade:
    grade = await grade_repository.update_grade(id, model, exclude, session)
    if not grade:
        raise ObjectNotFoundError("Grade", id)
    return grade


# ___________________Delete___________________


async def delete_grade(id: int, soft: bool, session: AsyncSession) -> None:
    deleted = await grade_repository.delete_grade(id, soft, session)
    if not deleted:
        raise ObjectNotFoundError("Grade", id)
