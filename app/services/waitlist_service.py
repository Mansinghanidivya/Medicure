from app.models.waitlist import Waitlist
from app.models.user import User
from app import db
from datetime import datetime

class WaitlistService:
    @staticmethod
    def add_to_waitlist(patient_id, lab_id, test_id, preferred_date, priority='Normal'):
        entry = Waitlist(
            patient_id=patient_id,
            lab_id=lab_id,
            test_id=test_id,
            preferred_date=preferred_date,
            priority=priority
        )
        db.session.add(entry)
        db.session.commit()
        return entry

    @staticmethod
    def process_waitlist_on_cancellation(lab_id, cancelled_time):
        """When an appointment is cancelled, find the highest priority patient on the waitlist."""
        # Find waiting patients for this lab and date, ordered by priority and time added
        next_patient = Waitlist.query.filter_by(
            lab_id=lab_id, 
            preferred_date=cancelled_time.date(),
            status='Waiting'
        ).order_by(
            db.case(
                (Waitlist.priority == 'Emergency', 1),
                (Waitlist.priority == 'Urgent', 2),
                (Waitlist.priority == 'Normal', 3)
            ),
            Waitlist.added_at.asc()
        ).first()

        if next_patient:
            # Mark as notified (in a real system, send Email/SMS here)
            next_patient.status = 'Notified'
            db.session.commit()
            return next_patient
        return None