from sqlalchemy.ext.asyncio import AsyncSession

from ..api.schemas.subjects import SubjectPatch, SubjectPut
from ..api.exceptions.objects import ObjectAlreadyExists, ObjectNotFoundError

from ..modules.db.models import Subject

from ..repository import subjects as subject_repository
from ..repository import utils as repository_utils

SubjectTypeUpdate = SubjectPut | SubjectPatch

# ___________________Get__Post___________________


async def create_subject(obj, session: AsyncSession):
    if await subject_repository.is_subject_exists(session, Subject, obj.name):
        raise ObjectAlreadyExists(
            obj_type="Subject",
            name=obj.name,
        )
    new_subject = await subject_repository.create_subject(
        session, data=obj.model_dump()
    )
    return new_subject


async def get_subject(
    id: int,
    include_deleted: bool,
    session: AsyncSession,
    detailed: bool = False,
) -> Subject:
    subject = await subject_repository.get_subject(
        id,
        session,
        include_deleted=include_deleted,
        detailed=detailed,
    )
    if not subject:
        raise ObjectNotFoundError("Subject", id)
    return subject


# ___________________Patch__Put___________________


async def update_subject(
    id: int,
    model: SubjectTypeUpdate,
    session: AsyncSession,
    exclude: bool = False,
) -> Subject:

    new_name = getattr(model, "name", None)
    if new_name is not None and await repository_utils.is_taken(
        session, Subject, id, name=model.name
    ):
        raise ObjectAlreadyExists("Subject", new_name)

    subject = await subject_repository.update_subject(id, model, exclude, session)

    if not subject:
        raise ObjectNotFoundError("Subject", id)
    return subject


# ___________________Delete___________________


async def delete_subject(id: int, soft: bool, session: AsyncSession) -> None:
    deleted = await subject_repository.delete_subject(id, soft, session)
    if not deleted:
        raise ObjectNotFoundError("Subject", id)
    return
