from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.subjects import SubjectPatch, SubjectPut

SubjectTypeUpdate = SubjectPut | SubjectPatch

# ___________________Get__Post___________________


async def create_subject(obj, session: AsyncSession):
    pass


async def get_subject(id: int, code, session: AsyncSession):
    pass


# ___________________Patch__Put___________________


async def update_subject(
    id: int,
    person_data: SubjectTypeUpdate,
    session: AsyncSession,
):
    pass


# ___________________Delete___________________


async def delete_subject(id: int, code, soft: bool, session: AsyncSession) -> None:
    pass
