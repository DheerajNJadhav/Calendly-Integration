from pydantic import BaseModel, EmailStr
from typing import List, Optional

class Slot(BaseModel):
    start_time: str
    end_time: str
    available: bool

class AvailabilityResponse(BaseModel):
    date: str
    available_slots: List[Slot]

class Patient(BaseModel):
    name: str
    email: EmailStr
    phone: str

class BookingRequest(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    patient: Patient
    reason: Optional[str] = None

class BookingDetails(BaseModel):
    appointment_type: str
    date: str
    start_time: str
    end_time: str
    patient: Patient
    reason: Optional[str]

class BookingResponse(BaseModel):
    booking_id: str
    status: str
    confirmation_code: str
    details: BookingDetails

class ChatRequest(BaseModel):
    user_input: str
    context: Optional[dict] = {}

class ChatResponse(BaseModel):
    reply: str
    follow_up: Optional[dict] = {}

class FAQRequest(BaseModel):
    question: str
class FAQResponse(BaseModel):
    query: str
    answers: List[str]
