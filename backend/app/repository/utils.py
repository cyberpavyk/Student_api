from sqlalchemy.ext.asyncio import AsyncSession
from . import base as base_repo


async def is_taken(
    session: AsyncSession,
    model: type,
    exclude_id: int | None = None,
    **filters,
) -> bool:
    return await base_repo.is_taken(session, model, exclude_id, **filters)
