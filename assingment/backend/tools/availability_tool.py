from datetime import datetime, timedelta
from models.schemas import Slot
import json, os
BASE_DIR = os.path.join(os.path.dirname(__file__), "..", "..", "data")
SCHEDULE_FILE = os.path.join(BASE_DIR, "doctor_schedule.json")
BOOKINGS_FILE = os.path.join(BASE_DIR, "bookings_in_memory.json")

APPOINTMENT_DURATIONS = {
    "consultation": 30,
    "followup": 15,
    "physical": 45,
    "specialist": 60,
}

def _load_schedule():
    with open(SCHEDULE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _load_bookings():
    if not os.path.exists(BOOKINGS_FILE):
        with open(BOOKINGS_FILE, "w", encoding="utf-8") as f:
            json.dump([], f)
    with open(BOOKINGS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _time_to_str(dt):
    return dt.strftime("%H:%M")

def generate_slots_for_date(date_str: str, appointment_type: str):
    if appointment_type not in APPOINTMENT_DURATIONS:
        raise ValueError("Unknown appointment_type")
    schedule = _load_schedule()
    dt = datetime.strptime(date_str, "%Y-%m-%d").date()
    weekday = dt.strftime("%A").lower()
    working = schedule.get("working_hours", {}).get(weekday)
    if not working:
        return []
    start = datetime.strptime(working["start"], "%H:%M")
    end = datetime.strptime(working["end"], "%H:%M")
    # combine with date
    start_dt = datetime.combine(dt, start.time())
    end_dt = datetime.combine(dt, end.time())
    duration = APPOINTMENT_DURATIONS[appointment_type]
    bookings = _load_bookings()
    slots = []
    current = start_dt
    while current + timedelta(minutes=duration) <= end_dt:
        st = current
        en = current + timedelta(minutes=duration)
        conflict = False
        for b in bookings:
            if b["details"]["date"] != date_str:
                continue
            b_start = datetime.strptime(f"{b['details']['date']} {b['details']['start_time']}", "%Y-%m-%d %H:%M")
            b_end = datetime.strptime(f"{b['details']['date']} {b['details']['end_time']}", "%Y-%m-%d %H:%M")
            if not (en <= b_start or st >= b_end):
                conflict = True
                break
        slots.append(Slot(start_time=_time_to_str(st), end_time=_time_to_str(en), available=not conflict))
        current = en
    return slots
