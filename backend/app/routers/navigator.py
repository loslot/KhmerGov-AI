"""AI Public Service Navigator endpoints."""

from fastapi import APIRouter

from app.schemas import NavigateServiceRequest, QuickServiceSummary, ServiceRoadmap
from app.services.dataef_client import fetch_nbc_exchange_rate
from app.services.gemini_service import generate_service_roadmap
from app.services.seed_data import get_quick_services

router = APIRouter(prefix="/api", tags=["Navigator"])


@router.get("/services", response_model=list[QuickServiceSummary])
async def list_quick_services() -> list[QuickServiceSummary]:
    """Return the 5 official quick-select Cambodian public services with live USD conversion."""
    rate = await fetch_nbc_exchange_rate()
    return get_quick_services(rate.rate_khr)


@router.post("/navigate-service", response_model=ServiceRoadmap)
async def navigate_service(payload: NavigateServiceRequest) -> ServiceRoadmap:
    """Return a structured bilingual ServiceRoadmap for the citizen's request and location."""
    rate = await fetch_nbc_exchange_rate()
    return await generate_service_roadmap(
        query=payload.query,
        service_id=payload.service_id,
        language=payload.language,
        exchange_rate_khr=rate.rate_khr,
        location=payload.location,
    )
