from pydantic import BaseModel, Field
from typing import Optional

from .base import TimestampRead, SoftDeleteRead
from .short import FacultyShort, StudentShort


class GroupCreate(BaseModel):
    name: str
    faculty_id: int


class GroupRead(TimestampRead, SoftDeleteRead):
    id: int
    name: str
    faculty_id: int


class GroupDetail(GroupRead):
    faculty: FacultyShort
    students: list[StudentShort]


class GroupPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=64)
    faculty_id: Optional[int] = Field(default=None, gt=0)


class GroupPut(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    faculty_id: int = Field(gt=0)
