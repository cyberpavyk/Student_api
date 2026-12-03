from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.models import (
    StudentCreate,
    ProfessorCreate,
    ProfessorPatch,
    StudentPatch,
    ProfessorPut,
    StudentPut,
)
from ..api.exceptions.people import (
    GroupNotFoundError,
    PersonAlreadyExistsError,
    PersonNotFoundError,
)
from ..repository import people as people_repository
from ..db.models import Student, Professor
from ..modules.enums.people import PersonCodeEnum

PersonTypeCreate = StudentCreate | ProfessorCreate
PersonTypePatch = StudentPatch | ProfessorPatch
PersonTypePut = StudentPut | ProfessorPut
PersonType = Student | Professor

# ___________________Get__Post___________________


async def create_person(
    person: PersonTypeCreate, session: AsyncSession
) -> PersonType | None:

    if await people_repository.is_person_exists(  # сделать depends
        session, model=person, username=person.username
    ):
        raise PersonAlreadyExistsError(
            person_type="Student" if isinstance(person, StudentCreate) else "Professor",
            username=person.username,
        )

    new_person = await people_repository.create_person(session, person)

    if not new_person:
        if isinstance(person, StudentCreate):
            raise GroupNotFoundError(group_id=str(person.group_id))

    return new_person


async def get_person(
    id: int, code: PersonCodeEnum, session: AsyncSession
) -> PersonType:

    person = await people_repository.get_person(id, code, session)
    if not person:
        pt = "Student" if code == PersonCodeEnum.STUDENT else "Professor"
        raise PersonNotFoundError(person_type=pt, person_id=id)
    return person


# ___________________Patch__Put___________________
# обьеденить в одну функцию либо тут либбо в репозитории


async def patch_person(
    id: int, person_data: PersonTypePatch, session: AsyncSession
) -> PersonType:
    person = await people_repository.patch_person(id, person_data, session)
    if not person:
        pt = "Student" if isinstance(person_data, StudentPatch) else "Professor"
        raise PersonNotFoundError(person_type=pt, person_id=id)
    return person


async def put_person(
    id: int, person_data: PersonTypePut, session: AsyncSession
) -> PersonType:
    person = await people_repository.put_person(id, person_data, session)
    if not person:
        pt = "Student" if isinstance(person_data, StudentPut) else "Professor"
        raise PersonNotFoundError(person_type=pt, person_id=id)
    return person


# ___________________Delete___________________


async def delete_person(
    id: int, model: PersonCodeEnum, soft: bool, session: AsyncSession
) -> None:
    deleted = await people_repository.delete_person(id, model, soft, session)
    if not deleted:
        pt = "Student" if model == PersonCodeEnum.STUDENT else "Professor"
        raise PersonNotFoundError(person_type=pt, person_id=id)

    return
