from typing import Tuple, Dict
from tools.availability_tool import generate_slots_for_date
from tools.booking_tool import try_book_slot
import re
class SchedulingAgent:
    """A simple rule-based scheduling agent that can:
    - detect booking intent
    - ask for appointment type/date
    - suggest slots
    - accept a booking request (expects structured input)
    This is a minimal coordinator to illustrate tool calling.
    """
    def __init__(self):
        self.state = {}
    def handle_message(self, text: str, context: Dict) -> Tuple[str, Dict]:
        text_l = text.lower()
        # simple intents
        if any(k in text_l for k in ("book","appointment","see the doctor")):
            return ("Sure — what type of appointment do you need? (consultation, followup, physical, specialist)", {})
        if text_l.strip() in ("consultation","followup","physical","specialist"):
            return (f"Got it. What date would you like? (YYYY-MM-DD)", {"appointment_type": text_l.strip()})
        m = re.search(r"(\\d{4}-\\d{2}-\\d{2})", text)
        if m:
            date = m.group(1)
            apt = context.get("appointment_type") or "consultation"
            slots = generate_slots_for_date(date_str=date, appointment_type=apt)
            if not slots:
                return (f"No availability on {date}. Would you like another date?", {})
            # return top 5 available
            avail = [s for s in slots if s.available][:5]
            if not avail:
                return (f"No free slots on {date} for {apt}. Would you like another date or to join a waitlist?", {})
            msg = f"I found these {len(avail)} slots on {date}:\n" + "\n".join([f"{s.start_time} - {s.end_time}" for s in avail])
            msg += "\nWhich one should I book? Provide time like '2024-01-15 10:00' along with your name, email, phone and reason." 
            return (msg, {"date": date, "appointment_type": apt})
        # booking structured command: very simple parse
        if "book:" in text_l:
            # expected format: book: 2024-01-15 10:00; name:...; email:...; phone:...; reason:...
            parts = dict([p.strip().split(":",1) for p in text.split(";") if ":" in p])
            try:
                apt = parts.get("type","consultation").strip()
                date_time = parts.get("datetime").strip()
                date, time = date_time.split()
                class Patient:
                    def __init__(self,n,e,p): 
                        self.name=n; self.email=e; self.phone=p
                    def dict(self): return {"name":self.name,"email":self.email,"phone":self.phone}
                patient = Patient(parts.get("name").strip(), parts.get("email").strip(), parts.get("phone").strip())
                reason = parts.get("reason","").strip()
                # build a simple req-like object
                class Req:
                    pass
                req = Req()
                req.appointment_type = apt
                req.date = date
                req.start_time = time
                req.patient = patient
                req.reason = reason
                booking = try_book_slot(req)
                if booking is None:
                    return ("Sorry, that slot is no longer available.", {})
                return (f"Booked! Confirmation code: {booking['confirmation_code']}", {"booking": booking})
            except Exception as e:
                return ("Could not parse booking command. Please follow format: book: datetime; name:...; email:...; phone:...; reason:...", {})
        return ("I can help schedule appointments or answer FAQs. Say 'book' to start or ask a clinic question.", {})
