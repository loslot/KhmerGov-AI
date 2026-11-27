"""DataEF Open API Client (https://data.mef.gov.kh/api/v1) with local JSON fallback."""

import json
import logging
from datetime import date
from functools import lru_cache
from pathlib import Path
from typing import Any, Literal

import httpx

from app.config import get_settings
from app.schemas import (
    DatasetCatalogItem,
    DatasetsResponse,
    ExchangeRateResponse,
    LocationRecord,
    LocationsResponse,
)

logger = logging.getLogger(__name__)

FALLBACK_LOCATIONS_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "cambodia_locations_fallback.json"
)

FALLBACK_DATASETS: list[DatasetCatalogItem] = [
    DatasetCatalogItem(
        id="pd_66a8603a00604c000123e147",
        title_kh="បញ្ជីឈ្មោះរដ្ឋបាលភូមិសាស្ត្រកម្ពុជា (រាជធានី-ខេត្ត ក្រុង-ស្រុក-ខណ្ឌ ឃុំ-សង្កាត់ ភូមិ)",
        title_en="Cambodia Administrative Divisions Gazetteer (Province, District, Commune, Village)",
        description_kh="ទិន្នន័យកូដ និងឈ្មោះផ្លូវការនៃអង្គភាពរដ្ឋបាលភូមិសាស្ត្រកម្ពុជា ទាំងភាសាខ្មែរ និងអង់គ្លេស",
        description_en="Official Cambodia administrative boundary codes and bilingual names across all 14,576 villages.",
        organization_kh="ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ (DataEF)",
        organization_en="Ministry of Economy and Finance (DataEF)",
        category_kh="រដ្ឋបាលសាធារណៈ",
        category_en="Public Administration",
        updated_at="2026-09-24",
        formats=["JSON", "CSV"],
        api_url="https://data.mef.gov.kh/api/v1/public-datasets/pd_66a8603a00604c000123e147/json",
        record_count=14576,
    ),
    DatasetCatalogItem(
        id="nbc_realtime_exchange_rate",
        title_kh="អត្រាប្តូរប្រាក់ផ្លូវការធនាគារជាតិនៃកម្ពុជា (NBC Real-Time)",
        title_en="National Bank of Cambodia (NBC) Real-Time Exchange Rate",
        description_kh="អត្រាប្តូរប្រាក់ប្រចាំថ្ងៃផ្លូវការប្រាក់រៀលធៀបនឹងដុល្លារអាមេរិក និងរូបិយប័ណ្ណសំខាន់ៗ",
        description_en="Official daily reference exchange rate for KHR/USD and major currencies from NBC via DataEF.",
        organization_kh="ធនាគារជាតិនៃកម្ពុជា (NBC)",
        organization_en="National Bank of Cambodia (NBC)",
        category_kh="ហិរញ្ញវត្ថុ និងធនាគារ",
        category_en="Finance & Banking",
        updated_at=date.today().isoformat(),
        formats=["JSON"],
        api_url="https://data.mef.gov.kh/api/v1/realtime-api/exchange-rate?currency_id=USD",
        record_count=1,
    ),
    DatasetCatalogItem(
        id="pd_67b6a4a4cb47dc00012464a3",
        title_kh="ស្ថិតិហានិភ័យការងាររបស់បេឡាជាតិសន្តិសុខសង្គម (ប.ស.ស.)",
        title_en="Occupational Risk Investigation Results of NSSF Cambodia",
        description_kh="ទិន្នន័យប.ស.ស. ចែកតាមប្រភេទគ្រោះថ្នាក់ការងារ និងយេនឌ័រ",
        description_en="Occupational risk investigation metrics published by Cambodia's National Social Security Fund (NSSF).",
        organization_kh="បេឡាជាតិសន្តិសុខសង្គម (NSSF)",
        organization_en="National Social Security Fund (NSSF)",
        category_kh="ទីផ្សារការងារ និងពលកម្ម",
        category_en="Labor & Social Protection",
        updated_at="2026-09-24",
        formats=["CSV", "JSON"],
        api_url="https://data.mef.gov.kh/api/v1/public-datasets/pd_67b6a4a4cb47dc00012464a3/json",
        record_count=221,
    ),
    DatasetCatalogItem(
        id="pd_camdx_business_stats",
        title_kh="ស្ថិតិការចុះបញ្ជីអាជីវកម្មតាមថ្នាល CamDX (Single Portal)",
        title_en="Cambodia Single Portal (CamDX) Business Registration Statistics",
        description_kh="ទិន្នន័យសង្ខេបនៃការចុះបញ្ជីសហគ្រាសធុនតូច និងមធ្យមតាមប្រព័ន្ធឌីជីថល",
        description_en="Aggregated SME & corporate registration trends processed via the CamDX Single Portal.",
        organization_kh="ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ • CamDX",
        organization_en="Ministry of Economy and Finance • CamDX",
        category_kh="សេដ្ឋកិច្ចឌីជីថល",
        category_en="Digital Economy",
        updated_at="2026-09-24",
        formats=["JSON", "CSV"],
        api_url="https://data.mef.gov.kh/api/v1/public-datasets",
        record_count=1070,
    ),
]


@lru_cache
def _load_fallback_locations() -> dict[str, list[dict[str, Any]]]:
    with FALLBACK_LOCATIONS_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)


async def fetch_nbc_exchange_rate() -> ExchangeRateResponse:
    """Fetch live NBC USD/KHR rate from DataEF API with 4,050 KHR fallback."""
    settings = get_settings()
    url = f"{settings.dataef_base_url}/realtime-api/exchange-rate?currency_id=USD"
    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            payload = resp.json()
            data = payload.get("data", payload)
            avg = float(data.get("average") or data.get("bid") or settings.default_exchange_rate_khr)
            bid = float(data["bid"]) if data.get("bid") is not None else avg
            ask = float(data["ask"]) if data.get("ask") is not None else avg
            valid_date = str(data.get("valid_date") or date.today().isoformat())
            return ExchangeRateResponse(
                currency_pair="USD/KHR",
                rate_khr=avg,
                buy_rate_khr=bid,
                sell_rate_khr=ask,
                effective_date=valid_date,
                source="DataEF • National Bank of Cambodia (Live)",
                is_live=True,
            )
    except Exception as exc:
        logger.warning("DataEF exchange rate fallback triggered: %s", exc)
        return ExchangeRateResponse(
            currency_pair="USD/KHR",
            rate_khr=settings.default_exchange_rate_khr,
            buy_rate_khr=settings.default_exchange_rate_khr,
            sell_rate_khr=settings.default_exchange_rate_khr,
            effective_date=date.today().isoformat(),
            source="NBC Reference Fallback (Offline Mode)",
            is_live=False,
        )


async def fetch_locations(
    level: Literal["province", "district", "commune", "village", "raw"] = "province",
    province_code: str | None = None,
    district_code: str | None = None,
    commune_code: str | None = None,
    search: str | None = None,
    page: int = 1,
    page_size: int = 100,
) -> LocationsResponse:
    """Query DataEF dataset pd_66a8603a00604c000123e147 with automatic local fallback."""
    settings = get_settings()
    dataset_id = settings.dataef_locations_dataset_id
    fallback = _load_fallback_locations()

    # For 'raw' level (used in Open Data Explorer) or 'village' level, attempt live DataEF call first
    if level in ("raw", "village"):
        api_url = (
            f"{settings.dataef_base_url}/public-datasets/{dataset_id}/json"
            f"?page={page}&page_size={min(max(page_size, 1), 100)}"
        )
        try:
            async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
                resp = await client.get(api_url)
                resp.raise_for_status()
                payload = resp.json()
                raw_items = payload.get("items") or payload.get("data") or []
                total_items = int(payload.get("total_items") or len(raw_items))
                if raw_items:
                    if level == "raw":
                        if search:
                            q = search.lower()
                            raw_items = [
                                r for r in raw_items
                                if q in str(r.get("village_en", "")).lower()
                                or q in str(r.get("village_kh", "")).lower()
                                or q in str(r.get("village_code", "")).lower()
                                or q in str(r.get("commune_code", "")).lower()
                            ]
                        return LocationsResponse(
                            dataset_id=dataset_id,
                            level="raw",
                            total=total_items,
                            page=page,
                            page_size=page_size,
                            is_live=True,
                            source="DataEF Open API (Live)",
                            items=[
                                LocationRecord(
                                    code=str(r.get("village_code", "")),
                                    type_kh="ភូមិ",
                                    type_en="Phum",
                                    name_kh=str(r.get("village_kh", "")),
                                    name_en=str(r.get("village_en", "")),
                                    parent_code=str(r.get("commune_code", "")),
                                    province_code=str(r.get("province_code", "")),
                                    district_code=str(r.get("district_code", "")),
                                    commune_code=str(r.get("commune_code", "")),
                                )
                                for r in raw_items
                            ],
                            raw_records=raw_items,
                        )
        except Exception as exc:
            logger.warning("DataEF locations live API fallback triggered: %s", exc)

    # Hierarchical cascading selector (province -> district -> commune -> village)
    # Uses official Cambodia administrative division gazetteer synchronized with DataEF codes
    if level == "province":
        rows = fallback["provinces"]
        items = [
            LocationRecord(
                code=r["code"],
                type_kh=r["type_kh"],
                type_en=r["type_en"],
                name_kh=r["name_kh"],
                name_en=r["name_en"],
                province_code=r["code"],
                postal_code=r.get("postal_code"),
            )
            for r in rows
        ]
    elif level == "district":
        rows = [
            r for r in fallback["districts"]
            if not province_code or r["province_code"] == province_code
        ]
        items = [
            LocationRecord(
                code=r["code"],
                type_kh=r["type_kh"],
                type_en=r["type_en"],
                name_kh=r["name_kh"],
                name_en=r["name_en"],
                parent_code=r["province_code"],
                province_code=r["province_code"],
                district_code=r["code"],
                postal_code=r.get("postal_code"),
            )
            for r in rows
        ]
    elif level == "commune":
        rows = [
            r for r in fallback["communes"]
            if (not district_code or r["district_code"] == district_code)
            and (not province_code or r["province_code"] == province_code)
        ]
        items = [
            LocationRecord(
                code=r["code"],
                type_kh=r["type_kh"],
                type_en=r["type_en"],
                name_kh=r["name_kh"],
                name_en=r["name_en"],
                parent_code=r["district_code"],
                province_code=r["province_code"],
                district_code=r["district_code"],
                commune_code=r["code"],
                postal_code=r.get("postal_code"),
            )
            for r in rows
        ]
    else:
        rows = [
            r for r in fallback["villages"]
            if (not commune_code or r["commune_code"] == commune_code)
            and (not district_code or r["district_code"] == district_code)
            and (not province_code or r["province_code"] == province_code)
        ]
        items = [
            LocationRecord(
                code=r["code"],
                type_kh=r["type_kh"],
                type_en=r["type_en"],
                name_kh=r["name_kh"],
                name_en=r["name_en"],
                parent_code=r["commune_code"],
                province_code=r["province_code"],
                district_code=r["district_code"],
                commune_code=r["commune_code"],
            )
            for r in rows
        ]

    if search:
        q = search.lower()
        items = [
            item for item in items
            if q in item.name_en.lower() or q in item.name_kh.lower() or q in item.code.lower()
        ]

    total_items = len(items)
    start = (max(page, 1) - 1) * min(max(page_size, 1), 100)
    items = items[start : start + min(max(page_size, 1), 100)]

    raw_fallback = [
        {
            "province_code": i.province_code or "",
            "district_code": i.district_code or "",
            "commune_code": i.commune_code or "",
            "village_code": i.code,
            "village_kh": i.name_kh,
            "village_en": i.name_en,
        }
        for i in items
    ]

    return LocationsResponse(
        dataset_id=dataset_id,
        level=level,
        total=total_items,
        page=page,
        page_size=page_size,
        is_live=False,
        source="DataEF Gazetteer Local Cache (Fallback)",
        items=items,
        raw_records=raw_fallback,
    )


async def fetch_datasets(
    search: str | None = None,
    page: int = 1,
    page_size: int = 12,
) -> DatasetsResponse:
    """Fetch open datasets catalog from DataEF API with local catalog fallback."""
    settings = get_settings()
    api_url = f"{settings.dataef_base_url}/public-datasets?page={page}&page_size={min(max(page_size, 1), 50)}"
    if search:
        api_url += f"&search={httpx.QueryParams({'search': search})['search']}"

    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            resp = await client.get(api_url)
            resp.raise_for_status()
            payload = resp.json()
            raw_list = payload.get("data") or []
            total_items = int(payload.get("total_items") or len(raw_list))
            mapped: list[DatasetCatalogItem] = []
            for d in raw_list:
                ds_id = str(d.get("id", ""))
                org = d.get("organization") or {}
                cats = d.get("categories") or []
                first_cat = cats[0] if cats else {}
                fmt = str(d.get("format") or "JSON").upper()
                mapped.append(
                    DatasetCatalogItem(
                        id=ds_id,
                        title_kh=str(d.get("name_kh") or d.get("name") or ds_id),
                        title_en=str(d.get("name") or ds_id),
                        description_kh=str(d.get("description_kh") or d.get("description") or "ទិន្នន័យបើកចំហផ្លូវការ DataEF"),
                        description_en=str(d.get("description") or "Official DataEF open government dataset."),
                        organization_kh=str(org.get("name_kh") or org.get("name_en") or "ក្រសួងសេដ្ឋកិច្ច និងហិរញ្ញវត្ថុ"),
                        organization_en=str(org.get("name_en") or org.get("abbreviation") or "MEF Cambodia"),
                        category_kh=str(first_cat.get("name_kh") or "ទិន្នន័យសាធារណៈ"),
                        category_en=str(first_cat.get("name_en") or "Public Data"),
                        updated_at=str(d.get("updated_at") or "")[:10],
                        formats=[fmt, "JSON"] if fmt != "JSON" else ["JSON"],
                        api_url=f"{settings.dataef_base_url}/public-datasets/{ds_id}/json",
                        record_count=int(d["file_size"]) if str(d.get("file_size", "")).isdigit() else None,
                    )
                )
            if search and not mapped:
                # Filter fallback if search returned empty or endpoint ignored query
                pass
            return DatasetsResponse(
                total=total_items,
                page=page,
                page_size=page_size,
                is_live=True,
                source="DataEF Open API (https://data.mef.gov.kh/api/v1)",
                datasets=mapped,
            )
    except Exception as exc:
        logger.warning("DataEF datasets live API fallback triggered: %s", exc)
        filtered = FALLBACK_DATASETS
        if search:
            q = search.lower()
            filtered = [
                ds for ds in FALLBACK_DATASETS
                if q in ds.title_en.lower()
                or q in ds.title_kh.lower()
                or q in ds.description_en.lower()
                or q in ds.organization_en.lower()
                or q in ds.id.lower()
            ]
        total_items = len(filtered)
        start = (max(page, 1) - 1) * min(max(page_size, 1), 50)
        filtered = filtered[start : start + min(max(page_size, 1), 50)]
        return DatasetsResponse(
            total=total_items,
            page=page,
            page_size=page_size,
            is_live=False,
            source="DataEF Catalog Local Fallback (Offline Mode)",
            datasets=filtered,
        )
