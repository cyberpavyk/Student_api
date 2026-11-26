from typing import Any
from sqlalchemy.ext.asyncio import AsyncSession
from ..api.schemas.models import StudentCreate
from ..repository import people as people_repository
from ..db.models import Student, Professor


async def create_student(
    student: StudentCreate, session: AsyncSession
) -> Student | Professor | dict[str, Any]:
    # придумать условие которое позволит подставить model по pydantic форме запросе
    if await people_repository.is_person_exists(
        session, model=Student, username=student.username
    ):

        return {"error": "Student with this username already exsists"}

    new_student = await people_repository.create_person(session, student)

    if new_student is None:
        return {"error": "Group not found"}

    return new_student


async def get_student(id: int, session: AsyncSession) -> Any | dict[str, Any]:
    student = await people_repository.get_student(id, session)
    if student is None:
        return {"error": "No such person with this id"}
    return student
