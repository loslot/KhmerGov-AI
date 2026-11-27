"""Google Gemini API (google-genai SDK with gemini-2.5-flash) service + fallbacks."""

import io
import json
import logging
from typing import Any

from google import genai
from google.genai import types
from PIL import Image
from pydantic import BaseModel, Field

from app.config import get_settings
from app.schemas import (
    BilingualTip,
    DetectedFieldItem,
    DocumentVerifyResponse,
    LanguageCode,
    LocationSelection,
    RequiredDocumentItem,
    ServiceRoadmap,
    ServiceStepItem,
)
from app.services.camdx_connector import build_owso_guidance, get_camdx_metadata
from app.services.seed_data import (
    build_demo_document_verification,
    build_seeded_roadmap,
    match_seeded_service_id,
)

logger = logging.getLogger(__name__)


class _GeminiRoadmapPayload(BaseModel):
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
    official_fee_khr: int
    fee_notes_kh: str
    fee_notes_en: str
    processing_time_kh: str
    processing_time_en: str
    legal_reference_kh: str
    legal_reference_en: str
    required_documents: list[RequiredDocumentItem]
    steps: list[ServiceStepItem]
    rejection_prevention_tips: list[BilingualTip]


class _GeminiVerifyPayload(BaseModel):
    document_type_detected_kh: str
    document_type_detected_en: str
    readiness_score: int = Field(..., ge=0, le=100)
    status: str
    summary_kh: str
    summary_en: str
    detected_fields: list[DetectedFieldItem]
    correction_tips: list[BilingualTip]
    image_quality_kh: str
    image_quality_en: str


def _get_gemini_client() -> genai.Client | None:
    settings = get_settings()
    if not settings.gemini_api_key or settings.gemini_api_key.strip() in (
        "",
        "your_gemini_api_key_here",
    ):
        return None
    return genai.Client(api_key=settings.gemini_api_key.strip())


async def generate_service_roadmap(
    query: str,
    service_id: str | None,
    language: LanguageCode,
    exchange_rate_khr: float,
    location: LocationSelection | None = None,
) -> ServiceRoadmap:
    """Generate a bilingual Cambodia public service roadmap using Gemini 2.5 Flash or seeded fallback."""
    matched_id = match_seeded_service_id(query, service_id)
    client = _get_gemini_client()
    if client is None:
        return build_seeded_roadmap(
            query=query,
            service_id=service_id,
            language=language,
            exchange_rate_khr=exchange_rate_khr,
            location=location,
        )

    settings = get_settings()
    loc_text = ""
    if location and (location.province_en or location.province_kh):
        loc_text = (
            f"Citizen location: {location.village_en or ''} {location.commune_en or ''} "
            f"{location.district_en or ''} {location.province_en or ''} "
            f"({location.province_kh or ''} {location.district_kh or ''})."
        )

    prompt = f"""
You are KhmerGov Copilot, Cambodia's official Digital Government & CamDX Public Service Navigator AI.
Analyze the citizen's request and produce an accurate, actionable bilingual (Khmer `*_kh` AND English `*_en`) roadmap for Cambodia's public service ecosystem.

Citizen request: "{query}"
Suggested service key: "{matched_id}"
Preferred UI language: "{language}" (IMPORTANT: Still populate EVERY `*_kh` field in natural official Cambodian Khmer and EVERY `*_en` field in clear English!)
{loc_text}

Requirements:
- Use authentic Cambodian ministries (MEF, MoC, GDT, MLVT, NSSF, MOI/GDI, MPWT, OWSO) and official portals (registrationservices.gov.kh, tax.gov.kh, nssf.gov.kh, vehicle.mpwt.gov.kh).
- Provide realistic official KHR fees (integer), accurate processing days, required documents with unique `id` slugs, ordered steps (`channel` must be `"online"`, `"in_person"`, or `"hybrid"`), and rejection-prevention tips.
- Return valid JSON matching the requested schema.
""".strip()

    try:
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=_GeminiRoadmapPayload,
                temperature=0.2,
            ),
        )
        raw_text = response.text or ""
        parsed = _GeminiRoadmapPayload.model_validate(json.loads(raw_text))
        fee_usd = (
            round(parsed.official_fee_khr / exchange_rate_khr, 2)
            if exchange_rate_khr > 0
            else 0.0
        )
        return ServiceRoadmap(
            service_id=service_id or matched_id,
            service_type=parsed.service_type,
            title_kh=parsed.title_kh,
            title_en=parsed.title_en,
            subtitle_kh=parsed.subtitle_kh,
            subtitle_en=parsed.subtitle_en,
            responsible_ministry_kh=parsed.responsible_ministry_kh,
            responsible_ministry_en=parsed.responsible_ministry_en,
            ministry_code=parsed.ministry_code,
            portal_name_kh=parsed.portal_name_kh,
            portal_name_en=parsed.portal_name_en,
            portal_url=parsed.portal_url,
            camdx_integrated=parsed.camdx_integrated,
            camdx_metadata=get_camdx_metadata(service_id or matched_id),
            official_fee_khr=parsed.official_fee_khr,
            official_fee_usd=fee_usd,
            exchange_rate_used=exchange_rate_khr,
            fee_notes_kh=parsed.fee_notes_kh,
            fee_notes_en=parsed.fee_notes_en,
            processing_time_kh=parsed.processing_time_kh,
            processing_time_en=parsed.processing_time_en,
            owso_guidance=build_owso_guidance(service_id or matched_id, location),
            required_documents=parsed.required_documents,
            steps=parsed.steps,
            rejection_prevention_tips=parsed.rejection_prevention_tips,
            legal_reference_kh=parsed.legal_reference_kh,
            legal_reference_en=parsed.legal_reference_en,
            source_mode="gemini",
            requested_language=language,
        )
    except Exception as exc:
        logger.warning("Gemini roadmap generation failed, using seeded fallback: %s", exc)
        return build_seeded_roadmap(
            query=query,
            service_id=service_id,
            language=language,
            exchange_rate_khr=exchange_rate_khr,
            location=location,
        )


def _extract_image_dimensions(file_bytes: bytes) -> tuple[int, int] | None:
    try:
        with Image.open(io.BytesIO(file_bytes)) as img:
            return img.size
    except Exception:
        return None


async def verify_document_image(
    file_bytes: bytes,
    filename: str,
    content_type: str,
    service_type: str,
    language: LanguageCode,
) -> DocumentVerifyResponse:
    """Inspect an uploaded ID/form photo with Gemini 2.5 Flash Vision or deterministic demo fallback."""
    dims = _extract_image_dimensions(file_bytes)
    client = _get_gemini_client()
    if client is None:
        return build_demo_document_verification(
            service_type=service_type,
            filename=filename,
            file_size_bytes=len(file_bytes),
            image_dimensions=dims,
            language=language,
        )

    settings = get_settings()
    prompt = f"""
You are KhmerGov Copilot's Document Pre-Check AI for Cambodian public services.
Inspect the attached document/form image for service type: "{service_type}".
Primary UI language requested: "{language}". You MUST populate EVERY `*_kh` field in natural Cambodian Khmer and EVERY `*_en` field in clear English.

Check for:
1. Document type & completeness for Cambodian government submission (e.g., Khmer National ID, Birth Certificate, MoC/CamDX form, GDT Patent Tax, NSSF form, Vehicle Registration Card).
2. Readability of Khmer script / Latin text, official stamps, signatures/thumbprints, dates, and photo/cropping quality.
3. Readiness score from 0 to 100, and status strictly one of: "READY_TO_SUBMIT", "NEEDS_ATTENTION", "INCOMPLETE".
4. Do not invent sensitive personal numbers that aren't visible; mask middle digits if quoting IDs.
""".strip()

    try:
        mime = content_type if content_type.startswith("image/") else "image/jpeg"
        image_part = types.Part.from_bytes(data=file_bytes, mime_type=mime)
        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=[prompt, image_part],
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=_GeminiVerifyPayload,
                temperature=0.1,
            ),
        )
        parsed = _GeminiVerifyPayload.model_validate(json.loads(response.text or ""))
        norm_status = parsed.status.upper()
        if norm_status not in ("READY_TO_SUBMIT", "NEEDS_ATTENTION", "INCOMPLETE"):
            if parsed.readiness_score >= 80:
                norm_status = "READY_TO_SUBMIT"
            elif parsed.readiness_score >= 60:
                norm_status = "NEEDS_ATTENTION"
            else:
                norm_status = "INCOMPLETE"

        status_labels = {
            "READY_TO_SUBMIT": ("ត្រៀមរួចរាល់", "READY TO SUBMIT"),
            "NEEDS_ATTENTION": ("ត្រូវពិនិត្យបន្ថែម", "NEEDS ATTENTION"),
            "INCOMPLETE": ("មិនទាន់គ្រប់គ្រាន់", "INCOMPLETE"),
        }
        skh, sen = status_labels[norm_status]

        return DocumentVerifyResponse(
            service_type=service_type,
            document_type_detected_kh=parsed.document_type_detected_kh,
            document_type_detected_en=parsed.document_type_detected_en,
            readiness_score=parsed.readiness_score,
            status=norm_status,  # type: ignore[arg-type]
            status_label_kh=skh,
            status_label_en=sen,
            summary_kh=parsed.summary_kh,
            summary_en=parsed.summary_en,
            detected_fields=parsed.detected_fields,
            correction_tips=parsed.correction_tips,
            image_quality_kh=parsed.image_quality_kh,
            image_quality_en=parsed.image_quality_en,
            source_mode="gemini_vision",
            requested_language=language,
        )
    except Exception as exc:
        logger.warning("Gemini Vision verification failed, using demo fallback: %s", exc)
        return build_demo_document_verification(
            service_type=service_type,
            filename=filename,
            file_size_bytes=len(file_bytes),
            image_dimensions=dims,
            language=language,
        )
