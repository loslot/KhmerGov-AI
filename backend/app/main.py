"""FastAPI entrypoint for KhmerGov Copilot."""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import Base, engine
from app.routers import checklists, dataef, health, navigator, verification


@asynccontextmanager
async def lifespan(_app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="KhmerGov Copilot — AI Public Service & Document Navigator for Cambodia (CamDX & DataEF Integrated)",
        lifespan=lifespan,
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(health.router)
    app.include_router(navigator.router)
    app.include_router(verification.router)
    app.include_router(dataef.router)
    app.include_router(checklists.router)
    return app


app = create_app()
