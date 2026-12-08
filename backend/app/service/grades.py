from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.grades import GradePatch, GradePut

GradeTypeUpdate = GradePut | GradePatch

# ___________________Get__Post___________________


async def create_grade(obj, session: AsyncSession):
    pass


async def get_grade(id: int, code, session: AsyncSession):
    pass


# ___________________Patch__Put___________________


async def update_grade(
    id: int,
    person_data: GradeTypeUpdate,
    session: AsyncSession,
):
    pass


# ___________________Delete___________________


async def delete_grade(id: int, code, soft: bool, session: AsyncSession) -> None:
    pass
