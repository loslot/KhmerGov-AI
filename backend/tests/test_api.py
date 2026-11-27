"""End-to-end tests for KhmerGov Copilot FastAPI backend."""

import io
import os
import sys
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

# Use isolated test SQLite database
TEST_DB_PATH = Path(__file__).resolve().parent / "test_khmergov.db"
os.environ["DATABASE_URL"] = f"sqlite:///{TEST_DB_PATH}"
os.environ["GEMINI_API_KEY"] = ""  # Verify deterministic offline/demo mode cleanly

BACKEND_ROOT = Path(__file__).resolve().parent.parent
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

from app.database import Base, engine  # noqa: E402
from app.main import app  # noqa: E402


def setup_module() -> None:
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()
    Base.metadata.create_all(bind=engine)


def teardown_module() -> None:
    if TEST_DB_PATH.exists():
        TEST_DB_PATH.unlink()


client = TestClient(app)


def test_health_endpoint() -> None:
    res = client.get("/api/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "ok"
    assert data["dataef_dataset_id"] == "pd_66a8603a00604c000123e147"


def test_quick_services_list() -> None:
    res = client.get("/api/services")
    assert res.status_code == 200
    services = res.json()
    assert len(services) == 5
    ids = {s["service_id"] for s in services}
    assert {
        "camdx_sme_registration",
        "khmer_national_id",
        "gdt_patent_tax",
        "nssf_registration",
        "vehicle_transfer",
    }.issubset(ids)


def test_navigate_service_bilingual_and_owso_guidance() -> None:
    payload = {
        "query": "Renew Khmer National ID card",
        "service_id": "khmer_national_id",
        "language": "kh",
        "location": {
            "province_code": "12",
            "province_kh": "រាជធានីភ្នំពេញ",
            "province_en": "Phnom Penh",
            "district_code": "1201",
            "district_kh": "ខណ្ឌចំការមន",
            "district_en": "Chamkar Mon",
            "commune_code": "120101",
            "commune_kh": "សង្កាត់ទន្លេបាសាក់",
            "commune_en": "Tonle Basak",
        },
    }
    res = client.post("/api/navigate-service", json=payload)
    assert res.status_code == 200
    body = res.json()
    assert body["service_id"] == "khmer_national_id"
    assert body["requested_language"] == "kh"
    assert body["title_kh"]
    assert body["title_en"]
    assert body["official_fee_khr"] == 10000
    assert body["official_fee_usd"] > 0
    assert body["owso_guidance"] is not None
    assert "Tonle Basak" in body["owso_guidance"]["office_name_en"]
    assert len(body["required_documents"]) >= 3
    assert len(body["steps"]) >= 3


def test_verify_document_multipart_upload() -> None:
    img = Image.new("RGB", (900, 600), color=(240, 244, 249))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    res = client.post(
        "/api/verify-document",
        data={"service_type": "camdx_sme_registration", "language": "en"},
        files={"file": ("national_id_front.png", buf, "image/png")},
    )
    assert res.status_code == 200
    body = res.json()
    assert body["requested_language"] == "en"
    assert 0 <= body["readiness_score"] <= 100
    assert body["status"] in ("READY_TO_SUBMIT", "NEEDS_ATTENTION", "INCOMPLETE")
    assert body["summary_kh"]
    assert body["summary_en"]
    assert len(body["detected_fields"]) >= 3
    assert len(body["correction_tips"]) >= 1


def test_dataef_locations_cascading_and_fallback() -> None:
    prov = client.get("/api/dataef/locations?level=province")
    assert prov.status_code == 200
    prov_data = prov.json()
    assert prov_data["dataset_id"] == "pd_66a8603a00604c000123e147"
    assert len(prov_data["items"]) >= 5

    dist = client.get("/api/dataef/locations?level=district&province_code=12")
    assert dist.status_code == 200
    assert any(d["code"] == "1201" for d in dist.json()["items"])

    comm = client.get(
        "/api/dataef/locations?level=commune&province_code=12&district_code=1201"
    )
    assert comm.status_code == 200
    assert len(comm.json()["items"]) >= 1


def test_dataef_exchange_rate_and_datasets() -> None:
    rate_res = client.get("/api/dataef/exchange-rate")
    assert rate_res.status_code == 200
    assert rate_res.json()["rate_khr"] >= 3500

    ds_res = client.get("/api/dataef/datasets")
    assert ds_res.status_code == 200
    assert len(ds_res.json()["datasets"]) >= 1


def test_checklist_persistence_crud() -> None:
    create_payload = {
        "service_id": "gdt_patent_tax",
        "service_title_kh": "ការបង់ពន្ធប៉ាតង់ប្រចាំឆ្នាំ",
        "service_title_en": "GDT Annual Patent Tax",
        "language": "kh",
        "location_summary": "Chamkar Mon, Phnom Penh",
        "items": [
            {
                "id": "doc_tin",
                "name_kh": "វិញ្ញាបនបត្រ TIN",
                "name_en": "TIN Certificate",
                "description_kh": "លេខ TIN សកម្ម",
                "description_en": "Active TIN",
                "copies_required": 1,
                "original_required": False,
                "is_mandatory": True,
            },
            {
                "id": "doc_patent",
                "name_kh": "ប័ណ្ណប៉ាតង់ឆ្នាំមុន",
                "name_en": "Prior Patent Card",
                "description_kh": "ប័ណ្ណឆ្នាំចាស់",
                "description_en": "Prior year card",
                "copies_required": 1,
                "original_required": False,
                "is_mandatory": True,
            },
        ],
        "checked_item_ids": ["doc_tin"],
    }
    created = client.post("/api/checklists", json=create_payload)
    assert created.status_code == 201
    created_data = created.json()
    cid = created_data["id"]
    assert created_data["completion_percent"] == 50

    fetched = client.get(f"/api/checklists/{cid}")
    assert fetched.status_code == 200
    assert fetched.json()["checked_item_ids"] == ["doc_tin"]

    updated = client.patch(
        f"/api/checklists/{cid}",
        json={"checked_item_ids": ["doc_tin", "doc_patent"], "language": "en"},
    )
    assert updated.status_code == 200
    assert updated.json()["completion_percent"] == 100
    assert updated.json()["language"] == "en"
