from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.groups import GroupPatch, GroupPut

GroupTypeUpdate = GroupPut | GroupPatch

# ___________________Get__Post___________________


async def create_group(obj, session: AsyncSession):
    pass


async def get_group(id: int, code, session: AsyncSession):
    pass


# ___________________Patch__Put___________________


async def update_group(id: int, person_data: GroupTypeUpdate, session: AsyncSession):
    pass


# ___________________Delete___________________


async def delete_group(id: int, code, soft: bool, session: AsyncSession) -> None:
    pass
