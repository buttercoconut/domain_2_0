"""Pydantic schemas for request/response validation.

These schemas are used by FastAPI to validate incoming data and to
serialize outgoing data.  They are intentionally lightweight and
independent from the ORM models.
"""

from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class OfficeBase(BaseModel):
    name: str = Field(..., max_length=255)
    address: str = Field(..., max_length=512)
    capacity: int = Field(..., ge=1)


class OfficeCreate(OfficeBase):
    """Schema for creating a new office."""


class OfficeUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = Field(None, max_length=512)
    capacity: Optional[int] = Field(None, ge=1)


class OfficeInDBBase(OfficeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        orm_mode = True


class Office(OfficeInDBBase):
    """Schema returned by the API."""


__all__ = ["OfficeBase", "OfficeCreate", "OfficeUpdate", "OfficeInDBBase", "Office"]
