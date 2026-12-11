from typing import Any, Sequence, TypeVar

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm.interfaces import ORMOption

T = TypeVar("T")


def _select(model: type[T], include_deleted: bool = False):
    stmt = select(model)
    if not include_deleted:
        stmt = stmt.where(model.is_deleted.is_(False))  # type: ignore
    return stmt


async def get_by_id(
    session: AsyncSession,
    model: type[T],
    id: int,
    *,
    include_deleted: bool = False,
    options: Sequence[ORMOption] = (),
) -> T | None:
    stmt = (
        _select(model, include_deleted)
        .where(model.id == id)  # type: ignore
        .options(*options)
    )
    return (await session.execute(stmt)).scalar_one_or_none()


async def get_by(
    session: AsyncSession,
    model: type[T],
    *,
    include_deleted: bool = False,
    **filters: Any,
) -> T | None:
    stmt = _select(model, include_deleted).filter_by(**filters)
    return (await session.execute(stmt)).scalar_one_or_none()


async def get_list(
    session: AsyncSession,
    model: type[T],
    *,
    include_deleted: bool = False,
    limit: int = 100,
    offset: int = 0,
    **filters: Any,
) -> Sequence[T]:
    stmt = (
        _select(model, include_deleted)
        .filter_by(**filters)
        .order_by(model.id)  # type: ignore
        .limit(limit)
        .offset(offset)
    )
    return (await session.execute(stmt)).scalars().all()


async def exists(
    session: AsyncSession,
    model: type[T],
    *,
    include_deleted: bool = True,
    **filters: Any,
) -> bool:
    return (
        await get_by(
            session,
            model,
            include_deleted=include_deleted,
            **filters,
        )
        is not None
    )


async def create(
    session: AsyncSession,
    model: type[T],
    data: dict[str, Any],
) -> T:
    obj = model(**data)
    session.add(obj)
    await session.flush()
    await session.refresh(obj)
    return obj


async def update(
    session: AsyncSession,
    model: type[T],
    id: int,
    data: dict[str, Any],
) -> T | None:
    obj = await get_by_id(session, model, id)

    if obj is None:
        return None

    for field, value in data.items():
        setattr(obj, field, value)

    await session.flush()
    await session.refresh(obj)
    return obj


async def delete(
    session: AsyncSession,
    model: type[T],
    id: int,
    *,
    soft: bool = True,
) -> bool:
    obj = await get_by_id(session, model, id)

    if obj is None:
        return False

    if soft:
        obj.is_deleted = True  # type: ignore
    else:
        await session.delete(obj)

    await session.flush()
    return True


async def is_taken(
    session: AsyncSession,
    model: type,
    exclude_id: int | None = None,
    **filters,
) -> bool:
    other = await get_by(session, model, include_deleted=True, **filters)
    return other is not None and other.id != exclude_id
