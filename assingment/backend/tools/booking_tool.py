from datetime import datetime, timedelta
import uuid, json, os
BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")
BOOKINGS_FILE = os.path.join(BASE_DIR, "bookings_in_memory.json")
APPOINTMENT_DURATIONS = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "specialist": 60,
}

def _load_bookings():
    if not os.path.exists(BOOKINGS_FILE):
        with open(BOOKINGS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    with open(BOOKINGS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)
def _save_bookings(bookings):
    with open(BOOKINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(bookings, f, indent=2)
def _overlap(s1,e1,s2,e2):
    return not (e1 <= s2 or s1 >= e2)

def try_book_slot(req):
    # req is a pydantic object-like with attributes
    apt = req.appointment_type
    if apt not in APPOINTMENT_DURATIONS:
        return None
    duration = APPOINTMENT_DURATIONS[apt]
    start_dt = datetime.strptime(f"{req.date} {req.start_time}", "%Y-%m-%d %H:%M")
    end_dt = start_dt + timedelta(minutes=duration)
    bookings = _load_bookings()
    for b in bookings:
        if b['details']['date'] != req.date:
            continue
        b_start = datetime.strptime(f"{b['details']['date']} {b['details']['start_time']}", "%Y-%m-%d %H:%M")
        b_end = datetime.strptime(f"{b['details']['date']} {b['details']['end_time']}", "%Y-%m-%d %H:%M")
        if _overlap(start_dt, end_dt, b_start, b_end):
            return None
    booking_id = f"APPT-{uuid.uuid4().hex[:8].upper()}"
    confirmation_code = uuid.uuid4().hex[:6].upper()
    booking = {
        "booking_id": booking_id,
        "status": "confirmed",
        "confirmation_code": confirmation_code,
        "details": {
            "appointment_type": apt,
            "date": req.date,
            "start_time": req.start_time,
            "end_time": end_dt.strftime("%H:%M"),
            "patient": req.patient.dict(),
            "reason": req.reason
        }
    }
    bookings.append(booking)
    _save_bookings(bookings)
    return booking

def get_booking_by_id(booking_id):
    bookings = _load_bookings()
    for b in bookings:
        if b['booking_id'] == booking_id:
            return b
    return None
