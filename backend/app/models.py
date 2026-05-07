"""ORM models for the office management domain.

Currently we only have a simple ``Office`` entity that represents a
commercial office space.  The model can be extended with more fields as
the project grows.
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime
from .database import Base


class Office(Base):
    """Represents a commercial office.

    Attributes
    ----------
    id: int
        Primary key.
    name: str
        Human readable name of the office.
    address: str
        Physical address.
    capacity: int
        Number of people the office can accommodate.
    created_at: datetime
        Timestamp when the record was created.
    updated_at: datetime
        Timestamp when the record was last updated.
    """

    __tablename__ = "offices"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    address = Column(String(512), nullable=False)
    capacity = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def __repr__(self) -> str:  # pragma: no cover - trivial
        return f"<Office id={self.id} name={self.name}>"


__all__ = ["Office"]
