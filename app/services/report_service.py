from app.models.appointment import Appointment, Report
from app import db
import os

class ReportService:
    @staticmethod
    def finalize_report(appointment_id, technician_id, findings, severity, file_path=None):
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return False

        report = Report(
            appointment_id=appointment_id,
            technician_id=technician_id,
            findings=findings,
            severity=severity,
            file_path=file_path
        )
        
        appointment.status = 'Completed'
        db.session.add(report)
        db.session.commit()
        
        # Trigger notification
        from app.services.notification_service import NotificationService
        NotificationService.send_report_ready_alert(appointment.patient_id, appointment_id)
        return True