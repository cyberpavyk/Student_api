from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import func, DateTime, String, false
from typing import Optional

from datetime import datetime, date


# Mixins for code shortening
class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), onupdate=func.now(), server_default=func.now()
    )


class PersonMixin:
    name: Mapped[str] = mapped_column(String(64))
    surname: Mapped[str] = mapped_column(String(64))
    patronymic: Mapped[Optional[str]] = mapped_column(String(64))
    username: Mapped[str] = mapped_column(String(64), unique=True)
    birthday: Mapped[date]
    email: Mapped[str] = mapped_column(String(255), unique=True)


class SoftDeleteMixin:
    is_deleted: Mapped[bool] = mapped_column(
        default=False,
        server_default=false(),
        index=True,
    )
