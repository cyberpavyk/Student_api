from pydantic import BaseModel, Field, ConfigDict

from typing import Optional


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class GroupCreate(BaseModel):
    name: str
    faculty_id: int


class GroupRead(ORMModel):
    id: int
    name: str
    faculty_id: int
    faculty: str
    students: list


class GroupPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    faculty_id: Optional[int] = Field(default=None)


class GroupPut(BaseModel):
    name: Optional[str]
    faculty_id: Optional[int]
