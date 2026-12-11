from sqlalchemy.ext.asyncio import AsyncSession

from ..api.schemas.faculties import FacultyCreate
from ..modules.db.models import Faculty
from ..modules.types_defs.objects import FacultyTypeUpdate

from ..api.exceptions.objects import ObjectAlreadyExists, ObjectNotFoundError

from ..repository import faculties as faculty_repository
from ..repository import utils as repository_utils

# ___________________Get__Post___________________


async def create_faculty(obj: FacultyCreate, session: AsyncSession) -> Faculty:
    if await faculty_repository.is_faculty_exists(session, Faculty, obj.name):
        raise ObjectAlreadyExists(
            obj_type="Faculty",
            name=obj.name,
        )
    new_faculty = await faculty_repository.create_faculty(
        session, data=obj.model_dump()
    )
    return new_faculty


async def get_faculty(
    id: int,
    include_deleted: bool,
    session: AsyncSession,
    detailed: bool = False,
) -> Faculty:
    faculty = await faculty_repository.get_faculty(
        id,
        session,
        include_deleted=include_deleted,
        detailed=detailed,
    )
    if not faculty:
        raise ObjectNotFoundError("Faculty", id)
    return faculty


# ___________________Update___________________


async def update_faculty(
    id: int,
    model: FacultyTypeUpdate,
    session: AsyncSession,
    exclude: bool = False,
) -> Faculty:

    new_name = getattr(model, "name", None)
    if new_name is not None and await repository_utils.is_taken(
        session, Faculty, id, name=model.name
    ):
        raise ObjectAlreadyExists("Faculty", new_name)

    faculty = await faculty_repository.update_faculty(id, model, exclude, session)

    if not faculty:
        raise ObjectNotFoundError("Faculty", id)
    return faculty


# ___________________Delete___________________


async def delete_faculty(id: int, soft: bool, session: AsyncSession) -> None:
    deleted = await faculty_repository.delete_faculty(id, soft, session)
    if not deleted:
        raise ObjectNotFoundError("Faculty", id)
    return
