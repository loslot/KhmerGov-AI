# KhmerGov Copilot — AI Public Service & Document Navigator

**Built for CamDX Hackathon 2026: AI & Vibe Coding for Better Public Services**

KhmerGov Copilot is a full-stack, strictly bilingual (**ខ្មែរ / English**) civic-tech web application designed for Cambodia's public service ecosystem. It guides citizens and SME owners through government procedures, identifies local One Window Service Offices (**ការិយាល័យច្រកចេញចូលតែមួយ - OWSO**) using Cambodia's DataEF Gazetteer, converts official fees using the National Bank of Cambodia (NBC) exchange rate, and performs AI Document Pre-Check with Google Gemini 2.5 Flash Vision.

---

## Key Features & Official Integrations

1. **Strict Bilingual Parity (`ខ្មែរ (KH)` / `EN`) + Side-by-Side Mode:**
   - Instant language switcher persisted in `localStorage` and forwarded as `language: "kh" | "en"` to all backend endpoints.
   - **"បង្ហាញពីរភាសា / Side-by-Side (KH + EN)"** switch on both Service Roadmaps and Document Pre-Check reports.
   - Styled according to Cambodia Digital Government / CamDX / MEF civic-tech visual standards (`#0A2540` Institutional Navy, `#1B4D89` CamDX Royal Blue, `#C59B27` Sovereign Gold, `Kantumruy Pro` + `Plus Jakarta Sans` + `Inter`).

2. **AI Public Service Navigator (`ជំនួយការស្វែងរកសេវាសាធារណៈ`):**
   - Natural-language prompt + 5 pre-seeded official public services (CamDX SME Registration, Khmer National ID Renewal, GDT Patent Tax, NSSF Registration, Vehicle Ownership Transfer).
   - Cascading **DataEF Administrative Division Selector** (`Province → District → Commune → Village`) backed by dataset `pd_66a8603a00604c000123e147` with local JSON fallback.
   - Interactive Document Checklist with live progress bar, PostgreSQL persistence (`POST /api/checklists`, `PATCH /api/checklists/{id}`), and Print / Save PDF support.

3. **AI Document Pre-Check (`ពិនិត្យឯកសារមុនដាក់ពាក្យ`):**
   - Drag-and-drop upload or mobile camera capture (`capture="environment"`).
   - Evaluates image legibility, stamps, signatures, and required fields via **Gemini 2.5 Flash Vision** (`google-genai` SDK) with deterministic demo fallback when `GEMINI_API_KEY` is unset.
   - Returns a `0–100%` Readiness Score, civic semantic badge (`READY TO SUBMIT`, `NEEDS ATTENTION`, `INCOMPLETE`), detected fields checklist, and correction tips in both KH & EN.

4. **DataEF Open Data Explorer (`ទិន្នន័យបើកចំហ DataEF`):**
   - Live catalog proxy to `https://data.mef.gov.kh/api/v1/public-datasets` and live Cambodia administrative divisions viewer for `pd_66a8603a00604c000123e147`.
   - Real-time NBC `USD/KHR` exchange rate integration (`4,050 KHR` offline fallback).

---

## Architecture

- **Frontend:** Next.js 15 (App Router), TypeScript, Tailwind CSS v4, Lucide React (`frontend/`)
- **Backend:** FastAPI, Pydantic v2, SQLAlchemy + PostgreSQL (`backend/`)
- **AI Engine:** Google Gemini (`google-genai` SDK, `gemini-2.5-flash`) with full pre-seeded fallback mode

---

## Run the Full Demo with Docker Compose

Requirements: Docker Engine with the Compose plugin, and ports `3000`, `5432`, and `8005` available.

From the project root:

```bash
cp .env.example .env
```

Open `.env` and set a local `POSTGRES_PASSWORD`. To enable live Gemini roadmap generation and document vision checks, add your own `GEMINI_API_KEY`; leave it empty to use the deterministic demo responses.

Build and start PostgreSQL, the FastAPI backend, and the Next.js frontend:

```bash
docker compose up --build
```

Open the demo:

- Web app: <http://localhost:3000>
- Backend API docs: <http://localhost:8005/docs>
- Health check: <http://localhost:8005/api/health>

The API waits for PostgreSQL's health check before starting. PostgreSQL data is stored in the `postgres_data` Docker volume, so it survives container restarts and `docker compose down`.

Useful commands from the project root:

```bash
docker compose logs -f api       # Follow backend logs
docker compose ps                # Show service status
docker compose down              # Stop services; keep database data
```

To permanently remove the demo database and its saved checklists, run `docker compose down -v`.

### Run the frontend/backend locally instead

Start PostgreSQL with `docker compose up -d db`. From `backend/`, activate your Python environment, install `requirements.txt`, set `DATABASE_URL` to a localhost URL (for example, `postgresql+psycopg://khmergov:your-password@localhost:5432/khmergov`), and run `uvicorn app.main:app --reload --port 8005`. In another terminal, set `NEXT_PUBLIC_API_BASE_URL=http://localhost:8005` and run `npm install && npm run dev` from `frontend/`.

---

## Backend API Endpoints

- `GET /api/health` — Service & configuration status
- `GET /api/services` — 5 official quick-select services with live KHR/USD fees
- `POST /api/navigate-service` — Bilingual `ServiceRoadmap` generator + OWSO location guidance
- `POST /api/verify-document` — Multipart image inspection returning `DocumentVerifyResponse`
- `GET /api/dataef/locations` — DataEF `pd_66a8603a00604c000123e147` locations + fallback
- `GET /api/dataef/exchange-rate` — Live NBC USD/KHR rate from DataEF + `4,050 KHR` fallback
- `GET /api/dataef/datasets` — Live DataEF open datasets catalog proxy
- `POST /api/checklists`, `GET /api/checklists/{id}`, `PATCH /api/checklists/{id}` — Persistent citizen checklists

---

## Running Tests

```bash
cd backend
.venv/bin/pytest -v
```
