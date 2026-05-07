"""FastAPI application entry point.

The application imports the router defined in ``app.api.routers`` and
mounts it.  It also ensures that the database tables are created on
startup.
"""

from __future__ import annotations

from fastapi import FastAPI

from .api.routers import router as office_router
from .database import init_models

app = FastAPI(title="Office Management API")

app.include_router(office_router)


@app.on_event("startup")
async def startup_event():
    # Create tables if they don't exist
    await init_models()


__all__ = ["app"]
