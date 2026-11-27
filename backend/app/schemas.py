"""Pydantic v2 schemas with strict bilingual (kh/en) support."""

from datetime import datetime
from typing import Any, Literal, Optional
from pydantic import BaseModel, Field

LanguageCode = Literal["kh", "en"]


class LocationSelection(BaseModel):
    province_code: Optional[str] = None
    province_kh: Optional[str] = None
    province_en: Optional[str] = None
    district_code: Optional[str] = None
    district_kh: Optional[str] = None
    district_en: Optional[str] = None
    commune_code: Optional[str] = None
    commune_kh: Optional[str] = None
    commune_en: Optional[str] = None
    village_code: Optional[str] = None
    village_kh: Optional[str] = None
    village_en: Optional[str] = None


class NavigateServiceRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=1000)
    service_id: Optional[str] = None
    language: LanguageCode = "kh"
    location: Optional[LocationSelection] = None


class RequiredDocumentItem(BaseModel):
    id: str
    name_kh: str
    name_en: str
    description_kh: str
    description_en: str
    copies_required: int = 1
    original_required: bool = True
    is_mandatory: bool = True


class ServiceStepItem(BaseModel):
    step_number: int
    channel: Literal["online", "in_person", "hybrid"]
    title_kh: str
    title_en: str
    description_kh: str
    description_en: str
    portal_or_office_kh: str
    portal_or_office_en: str
    estimated_duration_kh: str
    estimated_duration_en: str


class BilingualTip(BaseModel):
    title_kh: str
    title_en: str
    detail_kh: str
    detail_en: str


class CamDXServiceMetadata(BaseModel):
    xroad_service_code: str
    subsystem_code: str
    provider_agency_code: str
    provider_agency_kh: str
    provider_agency_en: str
    single_portal_url: str
    integrated_agencies: list[str]
    schema_version: str = "CamDX-XRoad-v7.3"


class OWSOGuidance(BaseModel):
    office_name_kh: str
    office_name_en: str
    jurisdiction_level_kh: str
    jurisdiction_level_en: str
    location_label_kh: str
    location_label_en: str
    service_hours_kh: str
    service_hours_en: str
    advice_kh: str
    advice_en: str


class ServiceRoadmap(BaseModel):
    service_id: str
    service_type: str
    title_kh: str
    title_en: str
    subtitle_kh: str
    subtitle_en: str
    responsible_ministry_kh: str
    responsible_ministry_en: str
    ministry_code: str
    portal_name_kh: str
    portal_name_en: str
    portal_url: str
    camdx_integrated: bool
    camdx_metadata: CamDXServiceMetadata
    official_fee_khr: int
    official_fee_usd: float
    exchange_rate_used: float
    fee_notes_kh: str
    fee_notes_en: str
    processing_time_kh: str
    processing_time_en: str
    owso_guidance: Optional[OWSOGuidance] = None
    required_documents: list[RequiredDocumentItem]
    steps: list[ServiceStepItem]
    rejection_prevention_tips: list[BilingualTip]
    legal_reference_kh: str
    legal_reference_en: str
    source_mode: Literal["gemini", "seeded_fallback"]
    requested_language: LanguageCode = "kh"


class QuickServiceSummary(BaseModel):
    service_id: str
    service_type: str
    title_kh: str
    title_en: str
    ministry_code: str
    responsible_ministry_kh: str
    responsible_ministry_en: str
    official_fee_khr: int
    official_fee_usd: float
    processing_time_kh: str
    processing_time_en: str
    camdx_integrated: bool


class DetectedFieldItem(BaseModel):
    field_name_kh: str
    field_name_en: str
    detected_value: str
    status: Literal["valid", "warning", "missing"]
    note_kh: str
    note_en: str


class DocumentVerifyResponse(BaseModel):
    service_type: str
    document_type_detected_kh: str
    document_type_detected_en: str
    readiness_score: int = Field(..., ge=0, le=100)
    status: Literal["READY_TO_SUBMIT", "NEEDS_ATTENTION", "INCOMPLETE"]
    status_label_kh: str
    status_label_en: str
    summary_kh: str
    summary_en: str
    detected_fields: list[DetectedFieldItem]
    correction_tips: list[BilingualTip]
    image_quality_kh: str
    image_quality_en: str
    source_mode: Literal["gemini_vision", "demo_fallback"]
    requested_language: LanguageCode = "kh"


class ExchangeRateResponse(BaseModel):
    currency_pair: str = "USD/KHR"
    rate_khr: float
    buy_rate_khr: Optional[float] = None
    sell_rate_khr: Optional[float] = None
    effective_date: str
    source: str
    is_live: bool


class LocationRecord(BaseModel):
    code: str
    type_kh: str
    type_en: str
    name_kh: str
    name_en: str
    parent_code: Optional[str] = None
    province_code: Optional[str] = None
    district_code: Optional[str] = None
    commune_code: Optional[str] = None
    postal_code: Optional[str] = None


class LocationsResponse(BaseModel):
    dataset_id: str
    level: Literal["province", "district", "commune", "village", "raw"]
    total: int
    page: int
    page_size: int
    is_live: bool
    source: str
    items: list[LocationRecord]
    raw_records: list[dict[str, Any]] = Field(default_factory=list)


class DatasetCatalogItem(BaseModel):
    id: str
    title_kh: str
    title_en: str
    description_kh: str
    description_en: str
    organization_kh: str
    organization_en: str
    category_kh: str
    category_en: str
    updated_at: str
    formats: list[str]
    api_url: str
    record_count: Optional[int] = None


class DatasetsResponse(BaseModel):
    total: int
    page: int
    page_size: int
    is_live: bool
    source: str
    datasets: list[DatasetCatalogItem]


class ChecklistCreateRequest(BaseModel):
    service_id: str
    service_title_kh: str
    service_title_en: str
    language: LanguageCode = "kh"
    location_summary: str = ""
    items: list[RequiredDocumentItem]
    checked_item_ids: list[str] = Field(default_factory=list)
    notes: str = ""


class ChecklistUpdateRequest(BaseModel):
    checked_item_ids: Optional[list[str]] = None
    notes: Optional[str] = None
    language: Optional[LanguageCode] = None


class ChecklistResponse(BaseModel):
    id: str
    service_id: str
    service_title_kh: str
    service_title_en: str
    language: LanguageCode
    location_summary: str
    items: list[dict[str, Any]]
    checked_item_ids: list[str]
    notes: str
    completion_percent: int
    created_at: datetime
    updated_at: datetime
