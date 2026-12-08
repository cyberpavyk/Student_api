from pydantic import BaseModel, ConfigDict, Field, EmailStr
from datetime import datetime, date


class PersonBase(BaseModel):
    name: str = Field(max_length=64)
    surname: str = Field(max_length=64)
    patronymic: str | None = Field(default=None, max_length=64)
    username: str = Field(max_length=64)
    birthday: date
    email: EmailStr


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class TimestampRead(ORMModel):
    created_at: datetime
    updated_at: datetime


class SoftDeleteRead(ORMModel):
    is_deleted: bool
