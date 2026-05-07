"""Repository layer abstracts database operations.

The repository pattern keeps the data access logic separate from the
business logic.  It also makes unit testing easier because the
repository can be mocked.
"""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select, update, delete
from sqlalchemy.ext.asyncio import AsyncSession

from .models import Office
from .schemas import OfficeCreate, OfficeUpdate


class OfficeRepository:
    """Repository for :class:`~app.models.Office`.

    Parameters
    ----------
    session: AsyncSession
        The database session used for all operations.
    """

    def __init__(self, session: AsyncSession):
        self.session = session

    async def get(self, office_id: int) -> Optional[Office]:
        result = await self.session.execute(select(Office).where(Office.id == office_id))
        return result.scalar_one_or_none()

    async def list(self, skip: int = 0, limit: int = 100) -> List[Office]:
        result = await self.session.execute(select(Office).offset(skip).limit(limit))
        return result.scalars().all()

    async def create(self, office_in: OfficeCreate) -> Office:
        office = Office(**office_in.dict())
        self.session.add(office)
        await self.session.flush()  # assign id
        return office

    async def update(self, office: Office, office_in: OfficeUpdate) -> Office:
        for field, value in office_in.dict(exclude_unset=True).items():
            setattr(office, field, value)
        await self.session.flush()
        return office

    async def delete(self, office: Office) -> None:
        await self.session.delete(office)
        await self.session.flush()


__all__ = ["OfficeRepository"]
