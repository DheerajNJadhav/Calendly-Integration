from fastapi import APIRouter, HTTPException, Query
from tools.availability_tool import generate_slots_for_date
from tools.booking_tool import try_book_slot, get_booking_by_id
from models.schemas import AvailabilityResponse, BookingRequest, BookingResponse
router = APIRouter()

@router.get("/availability", response_model=AvailabilityResponse)
def availability(date: str = Query(..., description="YYYY-MM-DD"),
                 appointment_type: str = Query(..., description="consultation|followup|physical|specialist")):
    try:
        slots = generate_slots_for_date(date_str=date, appointment_type=appointment_type)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return {"date": date, "available_slots": slots}

@router.post("/book", response_model=BookingResponse)
def book(req: BookingRequest):
    booking = try_book_slot(req)
    if booking is None:
        raise HTTPException(status_code=409, detail="Requested slot is not available.")
    # convert booking dict to BookingResponse handled automatically by FastAPI
    return booking

@router.get("/booking/{booking_id}")
def fetch_booking(booking_id: str):
    booking = get_booking_by_id(booking_id)
    if booking is None:
        raise HTTPException(status_code=404, detail="Booking not found.")
    return booking
