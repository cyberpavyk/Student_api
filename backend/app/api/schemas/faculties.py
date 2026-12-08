from pydantic import BaseModel, Field

from typing import Optional
from .base import TimestampRead, SoftDeleteRead


class FacultyCreate(BaseModel):
    name: str = Field(max_length=127)


class FacultyRead(TimestampRead, SoftDeleteRead, BaseModel):
    id: int
    name: str
    groups: list


class FacultyPatch(BaseModel):
    name: Optional[str] = Field(default=None, max_length=127)


class FacultyPut(BaseModel):
    name: str = Field(max_length=127)
