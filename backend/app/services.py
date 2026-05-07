"""Service layer contains business logic.

The service layer orchestrates repository calls and can contain
additional validation or processing that is not purely data‑access.
"""

from __future__ import annotations

from typing import List

from sqlalchemy.ext.asyncio import AsyncSession

from .models import Office
from .repositories import OfficeRepository
from .schemas import OfficeCreate, OfficeUpdate, Office as OfficeSchema


class OfficeService:
    """Business logic for office management."""

    def __init__(self, session: AsyncSession):
        self.repo = OfficeRepository(session)

    async def get_office(self, office_id: int) -> Office | None:
        return await self.repo.get(office_id)

    async def list_offices(self, skip: int = 0, limit: int = 100) -> List[Office]:
        return await self.repo.list(skip, limit)

    async def create_office(self, office_in: OfficeCreate) -> Office:
        # Example of a simple business rule: capacity must be > 0
        if office_in.capacity <= 0:
            raise ValueError("Capacity must be positive")
        return await self.repo.create(office_in)

    async def update_office(self, office_id: int, office_in: OfficeUpdate) -> Office:
        office = await self.repo.get(office_id)
        if not office:
            raise KeyError(f"Office {office_id} not found")
        return await self.repo.update(office, office_in)

    async def delete_office(self, office_id: int) -> None:
        office = await self.repo.get(office_id)
        if not office:
            raise KeyError(f"Office {office_id} not found")
        await self.repo.delete(office)


__all__ = ["OfficeService"]
