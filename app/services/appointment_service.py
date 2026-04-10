from app.models.appointment import Appointment
from app.models.lab import Test
from app import db
from datetime import datetime, timedelta

class AppointmentService:
    @staticmethod
    def check_slot_availability(lab_id, scheduled_time):
        """Checks if a 30-minute slot is already taken at a specific lab."""
        # Check for any appointment within 30 mins of requested time
        start_buffer = scheduled_time - timedelta(minutes=29)
        end_buffer = scheduled_time + timedelta(minutes=29)
        
        conflict = Appointment.query.filter(
            Appointment.lab_id == lab_id,
            Appointment.scheduled_time.between(start_buffer, end_buffer),
            Appointment.status != 'Cancelled'
        ).first()
        
        return conflict is None

    @staticmethod
    def create_appointment(patient_id, lab_id, test_id, scheduled_time, collection_type):
        if not AppointmentService.check_slot_availability(lab_id, scheduled_time):
            return None, "This time slot is already booked. Please choose another or join the waitlist."
        
        appointment = Appointment(
            patient_id=patient_id,
            lab_id=lab_id,
            test_id=test_id,
            scheduled_time=scheduled_time,
            collection_type=collection_type,
            status='Scheduled'
        )
        db.session.add(appointment)
        db.session.commit()
        return appointment, "Success"

    @staticmethod
    def cancel_appointment(appointment_id):
        appointment = Appointment.query.get(appointment_id)
        if appointment:
            appointment.status = 'Cancelled'
            db.session.commit()
            # Trigger waitlist promotion
            from app.services.waitlist_service import WaitlistService
            WaitlistService.process_waitlist_on_cancellation(appointment.lab_id, appointment.scheduled_time)
            return True
        return False