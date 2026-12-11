from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

# from sqlalchemy import select

from ..modules.db.models import Student, Professor, Group
from ..modules.enums.people import PersonCodeEnum
from ..modules.types_defs.people import (
    Converter,
    PersonTypeUpdate,
    PersonTypeCreate,
    PersonType,
)

from . import base as base_repo

DETAIL_OPTIONS = {
    Student: (
        joinedload(Student.group),
        selectinload(Student.subjects),
        selectinload(Student.grades),
    ),
    Professor: (selectinload(Professor.subjects),),
}


async def is_person_exists(
    session: AsyncSession,
    model: PersonTypeCreate,
    username: str,
) -> bool:
    conv = Converter[type(model)]
    return await base_repo.exists(
        session, conv, include_deleted=True, username=username
    )


async def create_professor(session: AsyncSession, data: dict):
    return await base_repo.create(session, Professor, data)


async def create_student(session: AsyncSession, data: dict):
    if data.get("group_id") is not None:
        if await base_repo.get_by_id(session, Group, data["group_id"]) is None:
            return None
    return await base_repo.create(session, Student, data)


async def get_person(
    id: int,
    code: PersonCodeEnum,
    session: AsyncSession,
    include_deleted: bool = False,
    detailed: bool = False,
) -> PersonType | None:
    options = DETAIL_OPTIONS[code.value] if detailed else ()

    return await base_repo.get_by_id(
        session, code.value, id, include_deleted=include_deleted, options=options
    )


async def update_person(
    id: int, model: PersonTypeUpdate, exclude_unset: bool, session: AsyncSession
) -> PersonType | None:
    conv = Converter[type(model)]
    return await base_repo.update(
        session,
        conv,
        id,
        data=model.model_dump(exclude_unset=exclude_unset),
    )


async def delete_person(
    id: int, code: PersonCodeEnum, soft: bool, session: AsyncSession
) -> bool:
    return await base_repo.delete(
        session,
        code.value,
        id,
        soft=soft,
    )
