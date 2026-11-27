"""Healthcheck endpoint."""

from fastapi import APIRouter

from app.config import get_settings

router = APIRouter(prefix="/api", tags=["Health"])


@router.get("/health")
async def health_check() -> dict:
    settings = get_settings()
    gemini_configured = bool(
        settings.gemini_api_key
        and settings.gemini_api_key.strip() not in ("", "your_gemini_api_key_here")
    )
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "gemini_configured": gemini_configured,
        "dataef_dataset_id": settings.dataef_locations_dataset_id,
    }
