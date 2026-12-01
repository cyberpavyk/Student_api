from typing import Any

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..db.models import Student, Professor, Group
from ..api.schemas.models import StudentCreate, ProfessorCreate
from ..modules.enums.people import PersonCodeEnum

PersonType = StudentCreate | ProfessorCreate


async def is_person_exists(
    session: AsyncSession,
    model: PersonType,
    username: str,
) -> bool:
    conv = Student if isinstance(model, StudentCreate) else Professor

    stpt = select(conv).where(conv.username == username)
    result = await session.execute(stpt)
    return result.scalar_one_or_none() is not None


async def create_person(
    session: AsyncSession, new_person: PersonType
) -> Student | Professor | dict[str, Any]:
    match new_person:
        case StudentCreate():
            if new_person.group_id is not None:
                grp = await session.get(Group, new_person.group_id)
                if grp is None:
                    return {"error": "Group not found"}
            person = Student(**new_person.model_dump(exclude_none=True))
        case ProfessorCreate():
            person = Professor(**new_person.model_dump(exclude_none=True))
        case _:
            raise TypeError(f"Unsupported type: {type(new_person)}")

    session.add(person)
    await session.flush()
    return person


async def get_person(id: int, code: PersonCodeEnum, session: AsyncSession):
    model = Student if code == PersonCodeEnum.STUDENT else Professor
    smtp = select(model).where(model.id == id)
    res = await session.execute(smtp)
    return res.scalar_one_or_none()
