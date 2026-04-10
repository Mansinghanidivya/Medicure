from datetime import datetime, timedelta
from app.models.appointment import Appointment

def is_slot_available(lab_id, requested_time):
    """
    Checks MySQL for any conflicting appointments in the same lab 
    at the same time.
    """
    # Assuming each appointment takes a 30-minute block
    # We check if any appointment exists within the same timestamp
    conflict = Appointment.query.filter_by(
        lab_id=lab_id,
        scheduled_time=requested_time
    ).filter(Appointment.status != 'Cancelled').first()
    
    return conflict is None

def get_available_slots(lab_id, date_obj):
    """
    Generates a list of 30-minute slots and checks their availability.
    """
    slots = []
    start_time = datetime.combine(date_obj, datetime.strptime("08:00", "%H:%M").time())
    end_time = datetime.combine(date_obj, datetime.strptime("20:00", "%H:%M").time())
    
    current = start_time
    while current < end_time:
        available = is_slot_available(lab_id, current)
        slots.append({
            "time": current.strftime("%H:%M"),
            "available": available
        })
        current += timedelta(minutes=30)
    return slots