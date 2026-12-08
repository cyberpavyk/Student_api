from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.faculties import FacultyPatch, FacultyPut

FacultyTypeUpdate = FacultyPut | FacultyPatch

# ___________________Get__Post___________________


async def create_faculty(obj, session: AsyncSession):
    pass


async def get_faculty(id: int, code, session: AsyncSession):
    pass


# ___________________Patch__Put___________________


async def update_faculty(
    id: int, person_data: FacultyTypeUpdate, session: AsyncSession
):
    pass


# ___________________Delete___________________


async def delete_faculty(id: int, code, soft: bool, session: AsyncSession) -> None:
    pass
