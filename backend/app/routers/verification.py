"""AI Document Pre-Check multipart verification endpoint."""

import io

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from PIL import Image, UnidentifiedImageError
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import VerificationAudit
from app.schemas import DocumentVerifyResponse, LanguageCode
from app.services.gemini_service import verify_document_image

router = APIRouter(prefix="/api", tags=["Document Pre-Check"])

MAX_UPLOAD_BYTES = 10 * 1024 * 1024  # 10 MB
MAX_IMAGE_PIXELS = 40_000_000


@router.post("/verify-document", response_model=DocumentVerifyResponse)
async def verify_document(
    file: UploadFile = File(...),
    service_type: str = Form("camdx_sme_registration"),
    language: LanguageCode = Form("kh"),
    db: Session = Depends(get_db),
) -> DocumentVerifyResponse:
    """Inspect uploaded document image/scan using Gemini Vision or demo fallback."""
    file_bytes = await file.read(MAX_UPLOAD_BYTES + 1)
    if not file_bytes:
        raise HTTPException(status_code=400, detail="Uploaded file is empty.")
    if len(file_bytes) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail="Uploaded file exceeds 10 MB limit.")

    try:
        with Image.open(io.BytesIO(file_bytes)) as image:
            if image.format not in {"JPEG", "PNG", "WEBP", "GIF", "BMP", "TIFF"}:
                raise HTTPException(status_code=415, detail="Unsupported image format.")
            if image.width * image.height > MAX_IMAGE_PIXELS:
                raise HTTPException(status_code=413, detail="Image dimensions exceed the 40 megapixel limit.")
            image.verify()
    except HTTPException:
        raise
    except (UnidentifiedImageError, OSError, ValueError):
        raise HTTPException(status_code=415, detail="Uploaded file is not a valid image.") from None

    result = await verify_document_image(
        file_bytes=file_bytes,
        filename=file.filename or "document.jpg",
        content_type=file.content_type or "image/jpeg",
        service_type=service_type,
        language=language,
    )

    audit = VerificationAudit(
        service_type=result.service_type,
        language=language,
        readiness_score=result.readiness_score,
        status=result.status,
        source_mode=result.source_mode,
    )
    db.add(audit)
    db.commit()

    return result
