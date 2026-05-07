"""API router for office endpoints.

All routes are defined here and then included in the main FastAPI
application.  Dependency injection is used to provide a database
session and the service layer.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from ..database import get_session
from ..schemas import OfficeCreate, OfficeUpdate, Office as OfficeSchema
from ..services import OfficeService

router = APIRouter(prefix="/offices", tags=["offices"])


async def get_office_service(session: AsyncSession = Depends(get_session)) -> OfficeService:
    return OfficeService(session)


@router.get("/", response_model=list[OfficeSchema])
async def read_offices(skip: int = 0, limit: int = 100, service: OfficeService = Depends(get_office_service)):
    offices = await service.list_offices(skip, limit)
    return offices


@router.get("/{office_id}", response_model=OfficeSchema)
async def read_office(office_id: int, service: OfficeService = Depends(get_office_service)):
    office = await service.get_office(office_id)
    if not office:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Office not found")
    return office


@router.post("/", response_model=OfficeSchema, status_code=status.HTTP_201_CREATED)
async def create_office(office_in: OfficeCreate, service: OfficeService = Depends(get_office_service)):
    office = await service.create_office(office_in)
    return office


@router.put("/{office_id}", response_model=OfficeSchema)
async def update_office(office_id: int, office_in: OfficeUpdate, service: OfficeService = Depends(get_office_service)):
    try:
        office = await service.update_office(office_id, office_in)
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Office not found")
    return office


@router.delete("/{office_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_office(office_id: int, service: OfficeService = Depends(get_office_service)):
    try:
        await service.delete_office(office_id)
    except KeyError:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Office not found")
    return None


__all__ = ["router"]
