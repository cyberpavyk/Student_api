from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..db.models import Student, Professor, Group
from ..api.schemas.models import (
    StudentCreate,
    ProfessorCreate,
    StudentPatch,
    ProfessorPatch,
    StudentPut,
    ProfessorPut,
)
from ..modules.enums.people import PersonCodeEnum

PersonCreateType = StudentCreate | ProfessorCreate
PersonTypePatch = StudentPatch | ProfessorPatch
PersonTypePut = StudentPut | ProfessorPut
PersonType = Student | Professor


# попробовать запихнуть в depends на слое сервис или на api
async def is_person_exists(
    session: AsyncSession,
    model: PersonCreateType,
    username: str,
) -> bool:
    conv = Student if isinstance(model, StudentCreate) else Professor

    stpt = select(conv).where(conv.username == username)
    result = await session.execute(stpt)
    return result.scalar_one_or_none() is not None


async def create_person(
    session: AsyncSession, new_person: PersonCreateType
) -> PersonType | None:
    match new_person:
        case StudentCreate():
            if new_person.group_id is not None:
                grp = await session.get(Group, new_person.group_id)
                if grp is None:
                    return None
            person = Student(**new_person.model_dump(exclude_none=True))
        case ProfessorCreate():
            person = Professor(**new_person.model_dump(exclude_none=True))

    session.add(person)
    await session.flush()
    return person


async def get_person(
    id: int, code: PersonCodeEnum, session: AsyncSession
) -> PersonType | None:

    model = Student if code == PersonCodeEnum.STUDENT else Professor
    smtp = select(model).where(model.id == id)
    res = await session.execute(smtp)
    return res.scalar_one_or_none()


# обьеденить
async def patch_person(
    id: int, data: PersonTypePatch, session: AsyncSession
) -> PersonType | None:
    conv = Student if isinstance(data, StudentPatch) else Professor

    result = await session.execute(select(conv).where(conv.id == id))
    person = result.scalar_one_or_none()
    if not person:
        return None

    update_data = data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(person, field, value)

    await session.flush()
    await session.refresh(person)
    return person


async def put_person(
    id: int, data: PersonTypePut, session: AsyncSession
) -> PersonType | None:
    conv = Student if isinstance(data, StudentPut) else Professor

    result = await session.execute(select(conv).where(conv.id == id))
    person = result.scalar_one_or_none()

    if not person:
        return None

    update_data = data.model_dump()

    for field, value in update_data.items():
        setattr(person, field, value)

    await session.flush()
    await session.refresh(person)
    return person


async def delete_person(
    id: int, model: PersonCodeEnum, soft: bool, session: AsyncSession
) -> bool:
    # conv result person во всех функциях перенести в
    # is_person_exsists а потом в depends
    conv = Student if model == PersonCodeEnum.STUDENT else Professor

    result = await session.execute(select(conv).where(conv.id == id))  # noqa: 402
    person = result.scalar_one_or_none()
    if not person:
        return False

    match soft:
        case True:
            person.is_deleted = True
        case False:
            await session.delete(person)

    await session.flush()

    return True
