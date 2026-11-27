"""Persistent citizen document checklist endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import SavedChecklist
from app.schemas import (
    ChecklistCreateRequest,
    ChecklistResponse,
    ChecklistUpdateRequest,
    LanguageCode,
)

router = APIRouter(prefix="/api/checklists", tags=["Checklists"])


def _to_response(row: SavedChecklist) -> ChecklistResponse:
    total = len(row.items or [])
    checked = len([cid for cid in (row.checked_item_ids or []) if any(i.get("id") == cid for i in (row.items or []))])
    pct = round((checked / total) * 100) if total > 0 else 0
    lang: LanguageCode = "en" if row.language == "en" else "kh"
    return ChecklistResponse(
        id=row.id,
        service_id=row.service_id,
        service_title_kh=row.service_title_kh,
        service_title_en=row.service_title_en,
        language=lang,
        location_summary=row.location_summary,
        items=row.items or [],
        checked_item_ids=row.checked_item_ids or [],
        notes=row.notes or "",
        completion_percent=pct,
        created_at=row.created_at,
        updated_at=row.updated_at,
    )


@router.post("", response_model=ChecklistResponse, status_code=201)
def create_checklist(
    payload: ChecklistCreateRequest,
    db: Session = Depends(get_db),
) -> ChecklistResponse:
    """Persist a citizen's service checklist to SQLite / PostgreSQL."""
    record = SavedChecklist(
        service_id=payload.service_id,
        service_title_kh=payload.service_title_kh,
        service_title_en=payload.service_title_en,
        language=payload.language,
        location_summary=payload.location_summary,
        items=[item.model_dump() for item in payload.items],
        checked_item_ids=payload.checked_item_ids,
        notes=payload.notes,
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return _to_response(record)


@router.get("/{checklist_id}", response_model=ChecklistResponse)
def get_checklist(
    checklist_id: str,
    db: Session = Depends(get_db),
) -> ChecklistResponse:
    """Retrieve a saved checklist by ID."""
    record = db.query(SavedChecklist).filter(SavedChecklist.id == checklist_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Checklist not found.")
    return _to_response(record)


@router.patch("/{checklist_id}", response_model=ChecklistResponse)
def update_checklist(
    checklist_id: str,
    payload: ChecklistUpdateRequest,
    db: Session = Depends(get_db),
) -> ChecklistResponse:
    """Update checked document IDs or notes for an existing checklist."""
    record = db.query(SavedChecklist).filter(SavedChecklist.id == checklist_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Checklist not found.")
    if payload.checked_item_ids is not None:
        record.checked_item_ids = payload.checked_item_ids
    if payload.notes is not None:
        record.notes = payload.notes
    if payload.language is not None:
        record.language = payload.language
    db.commit()
    db.refresh(record)
    return _to_response(record)
