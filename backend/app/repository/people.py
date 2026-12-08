from sqlalchemy.ext.asyncio import AsyncSession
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


# попробовать запихнуть в depends на слое сервис или на api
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
) -> PersonType | None:

    return await base_repo.get_by_id(
        session,
        code.value,
        id,
        include_deleted=include_deleted,
    )

    # smtp = select(model).where(model.id == id)
    # res = await session.execute(smtp)
    # return res.scalar_one_or_none()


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
    # result = await session.execute(select(conv).where(conv.id == id))
    # person = result.scalar_one_or_none()

    # if not person:
    #     return None

    # update_data = model.model_dump(exclude_unset=exclude_unset)

    # for field, value in update_data.items():
    #     setattr(person, field, value)

    # await session.flush()
    # await session.refresh(person)
    # return person


async def delete_person(
    id: int, code: PersonCodeEnum, soft: bool, session: AsyncSession
) -> bool:
    # conv result person во всех функциях перенести в
    # is_person_exsists а потом в depends
    return await base_repo.delete(
        session,
        code.value,
        id,
        soft=soft,
    )
    # result = await session.execute(select(conv).where(conv.id == id))
    # person = result.scalar_one_or_none()
    # if not person:
    #     return False

    # match soft:
    #     case True:
    #         person.is_deleted = True
    #     case False:
    #         await session.delete(person)

    # await session.flush()

    # return True
