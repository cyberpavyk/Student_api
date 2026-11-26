# from datetime import datetime
# from typing import Optional

# from sqlalchemy.ext.asyncio import AsyncSession
# # from backend.src.modules.db.registry import ENTITIES
# from db.models import Base

# from sqlalchemy import (
#     Column,
#     DateTime,
#     ForeignKey,
#     Numeric,
#     String,
#     Table,
#     and_,
#     case,
#     delete,
#     exists,
#     func,
#     insert,
#     not_,
#     or_,
#     select,
#     text,
#     update,
# )
# from sqlalchemy.dialects.postgresql import insert as pg_insert

# from sqlalchemy.orm import (
#     contains_eager,
#     joinedload,
#     mapped_column,
#     relationship,
#     selectinload,
# )
# from typing import TypeVar

# ModelType = TypeVar("ModelType", bound=Base)

# async def is_object_exsists(
#         session: AsyncSession,
#         model: type[ModelType],
#         data: dict[str, int | str]
#     ):
#     smtp = select


# # from backend.src.modules.schemas.enums import EntityName
# # from backend.src.modules.db.models
#  import Student, Grade, Group, Professor, Faculty, Subject


# # async def get_student_by_id(session: AsyncSession, id: int):
# #     return await session.get(Student, id)


# # # Students
# # async def get_all_students(session: AsyncSession):
# #     result = await session.execute(select(Student))
# #     return result.scalar.all()


# # async def update_student(session: AsyncSession, id: int, newData: StudentUpdate):
# #     student = await session.get(Student, id)
# #     if student is None:
# #         return
# #     student=


# # # Professors
# # async def get_all_professors(session: AsyncSession):
# #     result = await session.execute(select(Professor))
# #     return result.scalar.all()


# # # Groups
# # async def get_all_groups(session: AsyncSession):
# #     result = await session.execute(select(Group))
# #     return result.scalar.all()


# # # Faculties
# # async def get_all_faculties(session: AsyncSession):
# #     result = await session.execute(select(Faculty))
# #     return result.scalar.all()


# # # Subjects
# # async def get_all_subjects(session: AsyncSession):
# #     result = await session.execute(select(Subject))
# #     return result.scalar.all()


# # # Grades
# # async def get_all_grades(session: AsyncSession):
# #     result = await session.execute(select(Grade))
# #     return result.scalar.all()
