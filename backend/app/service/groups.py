from sqlalchemy.ext.asyncio import AsyncSession

from ..modules.db.models import Group
from ..modules.types_defs.objects import GroupTypeUpdate

from ..api.schemas.groups import GroupCreate
from ..api.exceptions.objects import ObjectAlreadyExists, ObjectNotFoundError


from ..repository import groups as group_repository
from ..repository import utils as repository_utils

# ___________________Get__Post___________________


async def create_group(obj: GroupCreate, session: AsyncSession) -> Group:
    if await group_repository.is_group_exists(session, Group, obj.name):
        raise ObjectAlreadyExists(
            obj_type="Group",
            name=obj.name,
        )
    new_group = await group_repository.create_group(session, data=obj.model_dump())
    return new_group


async def get_group(
    id: int,
    include_deleted: bool,
    session: AsyncSession,
    detailed: bool = False,
) -> Group:
    group = await group_repository.get_group(
        id,
        session,
        include_deleted=include_deleted,
        detailed=detailed,
    )
    if not group:
        raise ObjectNotFoundError("Group", id)
    return group


# ___________________Update___________________


async def update_group(
    id: int,
    model: GroupTypeUpdate,
    session: AsyncSession,
    exclude: bool = False,
) -> Group:
    new_name = getattr(model, "name", None)
    if new_name is not None and await repository_utils.is_taken(
        session, Group, id, name=model.name
    ):
        raise ObjectAlreadyExists("Group", new_name)
    group = await group_repository.update_group(id, model, exclude, session)

    if not group:
        raise ObjectNotFoundError("Group", id)
    return group


# ___________________Delete___________________


async def delete_group(id: int, soft: bool, session: AsyncSession) -> None:
    deleted = await group_repository.delete_group(id, soft, session)
    if not deleted:
        raise ObjectNotFoundError("Group", id)
