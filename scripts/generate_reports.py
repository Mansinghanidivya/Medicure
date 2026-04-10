import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app, db
from app.models.appointment import Appointment, Report

app = create_app('development')

def generate_dummy_report(appointment_id):
    with app.app_context():
        appt = Appointment.query.get(appointment_id)
        if not appt: return

        report = Report(
            appointment_id=appt.id,
            findings="All values within normal biological reference range.",
            severity="Normal",
            file_path="sample_report.pdf" # Dummy link
        )
        appt.status = "Completed"
        db.session.add(report)
        db.session.commit()
        print(f"✅ Report generated for Appointment #{appointment_id}")

if __name__ == "__main__":
    # Assuming Appointment #1 exists after running other scripts
    generate_dummy_report(1)