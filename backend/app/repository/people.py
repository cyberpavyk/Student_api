from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from ..db import models as db_models
from ..api.schemas.models import StudentCreate, ProfessorCreate

# ModelType = TypeVar("ModelType", bound=db_models.Base)
# type[ModelType]


async def is_person_exists(
    session: AsyncSession,
    model: type[db_models.Student | db_models.Professor],
    username: str,
) -> bool:
    stpt = select(model).where(model.username == username)
    result = await session.execute(stpt)
    return result.scalar_one_or_none() is not None


async def create_person(
    session: AsyncSession, new_person: StudentCreate | ProfessorCreate
) -> db_models.Student | db_models.Professor | None:
    match new_person:
        case StudentCreate():
            if new_person.group_id is not None:
                grp = await session.get(db_models.Group, new_person.group_id)
                if grp is None:
                    return None
            person = db_models.Student(**new_person.model_dump(exclude_none=True))
        case ProfessorCreate():
            person = db_models.Professor(**new_person.model_dump(exclude_none=True))
        case _:
            raise TypeError(f"Unsupported type: {type(new_person)}")

    session.add(person)
    await session.flush()
    return person


async def get_student(id: int, session: AsyncSession):
    smtp = select(db_models.Student).where(db_models.Student.id == id)
    res = await session.execute(smtp)
    return res.scalar_one_or_none()
