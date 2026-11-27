"""SQLAlchemy ORM models for persistent checklists and verification logs."""

import uuid
from datetime import datetime, timezone
from sqlalchemy import DateTime, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


def _utcnow() -> datetime:
    return datetime.now(timezone.utc)


class SavedChecklist(Base):
    """Persistent citizen checklist state linked to a public service roadmap."""

    __tablename__ = "saved_checklists"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    service_id: Mapped[str] = mapped_column(String(100), index=True)
    service_title_kh: Mapped[str] = mapped_column(String(300))
    service_title_en: Mapped[str] = mapped_column(String(300))
    language: Mapped[str] = mapped_column(String(8), default="kh")
    location_summary: Mapped[str] = mapped_column(String(400), default="")
    items: Mapped[list] = mapped_column(JSON, default=list)
    checked_item_ids: Mapped[list] = mapped_column(JSON, default=list)
    notes: Mapped[str] = mapped_column(Text, default="")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=_utcnow, onupdate=_utcnow
    )


class VerificationAudit(Base):
    """Non-PII metadata log for AI Document Pre-Check evaluations."""

    __tablename__ = "verification_audits"

    id: Mapped[str] = mapped_column(
        String(36), primary_key=True, default=lambda: str(uuid.uuid4())
    )
    service_type: Mapped[str] = mapped_column(String(120), index=True)
    language: Mapped[str] = mapped_column(String(8), default="kh")
    readiness_score: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(40))
    source_mode: Mapped[str] = mapped_column(String(40))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=_utcnow)
