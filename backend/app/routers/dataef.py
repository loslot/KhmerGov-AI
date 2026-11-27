"""DataEF Open API proxy endpoints (locations, NBC exchange rate, public datasets)."""

from typing import Literal
from fastapi import APIRouter, Query

from app.schemas import DatasetsResponse, ExchangeRateResponse, LocationsResponse
from app.services.dataef_client import (
    fetch_datasets,
    fetch_locations,
    fetch_nbc_exchange_rate,
)

router = APIRouter(prefix="/api/dataef", tags=["DataEF"])


@router.get("/locations", response_model=LocationsResponse)
async def get_locations(
    level: Literal["province", "district", "commune", "village", "raw"] = Query("province"),
    province_code: str | None = Query(None),
    district_code: str | None = Query(None),
    commune_code: str | None = Query(None),
    search: str | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(100, ge=1, le=100),
) -> LocationsResponse:
    """Fetch Cambodia administrative divisions from DataEF pd_66a8603a00604c000123e147 with local fallback."""
    return await fetch_locations(
        level=level,
        province_code=province_code,
        district_code=district_code,
        commune_code=commune_code,
        search=search,
        page=page,
        page_size=page_size,
    )


@router.get("/exchange-rate", response_model=ExchangeRateResponse)
async def get_exchange_rate() -> ExchangeRateResponse:
    """Fetch live NBC USD/KHR exchange rate from DataEF with 4,050 KHR fallback."""
    return await fetch_nbc_exchange_rate()


@router.get("/datasets", response_model=DatasetsResponse)
async def get_datasets(
    search: str | None = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(12, ge=1, le=50),
) -> DatasetsResponse:
    """Fetch live DataEF open dataset catalog with local fallback."""
    return await fetch_datasets(search=search, page=page, page_size=page_size)
