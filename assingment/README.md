# Appointment Scheduling Agent (Mock Calendly)

This repository contains a FastAPI backend that implements a mock Calendly-like integration,
a simple conversational scheduling agent, a small RAG FAQ system (keyword-based), and a
minimal frontend placeholder.

## Quick start (backend)
1. Create a virtualenv (Python 3.10+)
2. Install:
   ```bash
   pip install -r requirements.txt
   ```
3. Run:
   ```bash
   uvicorn backend.main:app --reload --port 8000
   ```
4. Open docs: http://localhost:8000/docs

## Endpoints (high level)
- `GET /api/calendly/availability?date=YYYY-MM-DD&appointment_type=<type>`
- `POST /api/calendly/book`
- `GET /api/calendly/booking/{booking_id}`
- `POST /api/chat/converse` (simple agent)
- `POST /api/rag/faq` (ask FAQ)

## Notes
- Bookings are stored in `data/bookings_in_memory.json` (file-backed).
- RAG is a simple keyword-matching retrieval over `data/clinic_info.json`.
- This is a mock intended for local testing and extension.
