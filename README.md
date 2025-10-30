# Asset & Parts Tracker API (MVP)

FastAPI-based backend for tracking assets, vendors, and calibration schedules. This MVP uses an **in-memory store** so CI stays fast; swap in a DB (SQLite/Postgres) later.

## Quickstart
```bash
python -m venv .venv && . .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
# visit http://127.0.0.1:8000/docs
```

## Tests
```bash
pytest -q
```

## Next
- Replace in-memory repo with SQLite + SQLAlchemy/SQLModel
- Alembic migrations + seed data
- Auth (JWT) and RBAC
