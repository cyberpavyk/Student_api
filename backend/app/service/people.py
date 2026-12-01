from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.models import (
    StudentCreate,
    ProfessorCreate,
    ProfessorPatch,
    StudentPatch,
)
from ..repository import people as people_repository
from ..db.models import Student, Professor
from ..modules.enums.people import PersonCodeEnum

PersonTypeCreate = StudentCreate | ProfessorCreate
PersonTypePatch = StudentPatch | ProfessorPatch


async def create_person(
    person: PersonTypeCreate, session: AsyncSession
) -> Student | Professor | dict[str, Any]:

    if await people_repository.is_person_exists(
        session, model=person, username=person.username
    ):
        return {"error": f"{Student if person == StudentCreate else Professor} \
                with this username already exsists"}

    new_person = await people_repository.create_person(session, person)

    if isinstance(new_person, dict):
        return new_person

    return new_person


async def get_person(
    id: int, code: PersonCodeEnum, session: AsyncSession
) -> Any | dict[str, Any]:

    person = await people_repository.get_person(id, code, session)
    if person is None:
        return {"error": "No such person with this id"}
    return person


async def patch_person(id: int, person_data: PersonTypePatch, session: AsyncSession):
    pass
