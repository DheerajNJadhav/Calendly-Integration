from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api import calendly_integration, chat, rag_api

app = FastAPI(title="Appointment Scheduling Agent (Mock Calendly)")

app.include_router(calendly_integration.router, prefix="/api/calendly", tags=["calendly"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(rag_api.router, prefix="/api/rag", tags=["rag"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
