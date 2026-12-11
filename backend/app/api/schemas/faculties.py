from pydantic import BaseModel, Field

from typing import Optional
from .base import TimestampRead, SoftDeleteRead
from .short import GroupShort


class FacultyCreate(BaseModel):
    name: str = Field(max_length=127)


class FacultyRead(TimestampRead, SoftDeleteRead):
    id: int
    name: str


class FacultyDetail(FacultyRead):
    groups: list[GroupShort]


class FacultyPatch(BaseModel):
    name: Optional[str] = Field(default=None, max_length=127)


class FacultyPut(BaseModel):
    name: str = Field(max_length=127)
