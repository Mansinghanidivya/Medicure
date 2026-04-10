from app.models.user import User
from flask import render_template

class NotificationService:
    @staticmethod
    def send_appointment_confirmation(patient_id, appointment_id):
        # Logic to call email_service.py or sms_service.py
        print(f"DEBUG: Sending confirmation to Patient {patient_id} for Appt {appointment_id}")
        pass

    @staticmethod
    def send_report_ready_alert(patient_id, appointment_id):
        # Logic to notify patient that their PDF is ready
        print(f"DEBUG: Report ready for Patient {patient_id}")
        pass