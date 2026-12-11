from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.people import StudentCreate, ProfessorCreate
from ..api.exceptions.people import (
    GroupNotFoundError,
    PersonAlreadyExistsError,
    PersonNotFoundError,
)
from ..repository import people as people_repository
from ..modules.enums.people import PersonCodeEnum
from ..modules.types_defs.people import (
    PersonTypeCreate,
    PersonType,
    PersonTypeUpdate,
    PutOrPatch,
    ConverterStr,
)


async def create_person(
    person: PersonTypeCreate, session: AsyncSession
) -> PersonType | None:

    if await people_repository.is_person_exists(  # сделать depends
        session, model=person, username=person.username
    ):
        conv = ConverterStr[type(person)]
        raise PersonAlreadyExistsError(
            person_type=conv,
            username=person.username,
        )
    match person:
        case StudentCreate():
            new_person = await people_repository.create_student(
                session,
                data=person.model_dump(),
            )
            if not new_person:
                raise GroupNotFoundError(group_id=str(person.group_id))
        case ProfessorCreate():
            new_person = await people_repository.create_professor(
                session,
                data=person.model_dump(),
            )
    return new_person


async def get_person(
    id: int,
    code: PersonCodeEnum,
    session: AsyncSession,
    include_deleted: bool,
    detailed: bool = False,
) -> PersonType:

    person = await people_repository.get_person(
        id,
        code,
        session,
        include_deleted,
        detailed,
    )
    if not person:
        raise PersonNotFoundError(person_type=code.value.__name__, person_id=id)
    return person


async def update_person(id: int, person_data: PersonTypeUpdate, session: AsyncSession):
    eu = PutOrPatch[type(person_data)]
    person = await people_repository.update_person(
        id=id, model=person_data, session=session, exclude_unset=eu
    )
    if not person:
        conv = ConverterStr[type(person_data)]
        raise PersonNotFoundError(person_type=conv, person_id=id)
    return person


async def delete_person(
    id: int, code: PersonCodeEnum, soft: bool, session: AsyncSession
) -> None:
    deleted = await people_repository.delete_person(id, code, soft, session)
    if not deleted:
        raise PersonNotFoundError(person_type=str(code.value), person_id=id)
    return
