import sys
import os
from datetime import datetime, timedelta

# Add the root directory to sys.path to ensure 'app' package is found
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.user import User
from app.models.lab import Lab, Test
from app.models.appointment import Appointment, Report

app = create_app('development')

def seed_appointments():
    with app.app_context():
        # 1. Verify Prerequisites exist
        patient = User.query.filter_by(role='patient').first()
        lab = Lab.query.first()
        
        if not patient or not lab:
            print("❌ Prerequisites missing!")
            print("Please run: \n1. python scripts/seed_data.py \n2. python scripts/create_sample_patient.py")
            return

        # Get available tests for the lab
        tests = Test.query.filter_by(lab_id=lab.id).all()
        if not tests:
            print("❌ No tests found in the database. Run seed_data.py first.")
            return

        now = datetime.utcnow()

        print(f"Generating appointments for {patient.full_name} at {lab.name}...")

        # --- APPOINTMENT 1: UPCOMING (Scheduled) ---
        # 2 days from now at 10:00 AM
        future_date = (now + timedelta(days=2)).replace(hour=10, minute=0, second=0, microsecond=0)
        appt_scheduled = Appointment(
            patient_id=patient.id,
            lab_id=lab.id,
            test_id=tests[0].id,
            scheduled_time=future_date,
            status='Scheduled',
            collection_type='Lab'
        )

        # --- APPOINTMENT 2: COMPLETED (With Report) ---
        # 5 days ago
        past_date = (now - timedelta(days=5))
        appt_completed = Appointment(
            patient_id=patient.id,
            lab_id=lab.id,
            test_id=tests[1].id if len(tests) > 1 else tests[0].id,
            scheduled_time=past_date,
            status='Completed',
            collection_type='Home'
        )
        
        # We add and commit here to get the ID for the report
        db.session.add_all([appt_scheduled, appt_completed])
        db.session.commit()

        # Add the Report for the completed appointment
        sample_report = Report(
            appointment_id=appt_completed.id,
            findings="Glucose Level: 95 mg/dL (Normal). Cholesterol: 180 mg/dL (Desirable). No abnormalities detected in the lipid profile.",
            severity='Normal',
            file_path='REP_sample_test.pdf',
            uploaded_at=now - timedelta(days=4)
        )

        # --- APPOINTMENT 3: CANCELLED ---
        # Yesterday
        yesterday = (now - timedelta(days=1))
        appt_cancelled = Appointment(
            patient_id=patient.id,
            lab_id=lab.id,
            test_id=tests[0].id,
            scheduled_time=yesterday,
            status='Cancelled',
            collection_type='Lab'
        )

        # --- APPOINTMENT 4: PROCESSING (Sample Collected) ---
        # 3 hours ago
        recent_date = (now - timedelta(hours=3))
        appt_processing = Appointment(
            patient_id=patient.id,
            lab_id=lab.id,
            test_id=tests[0].id,
            scheduled_time=recent_date,
            status='Processing',
            collection_type='Lab'
        )

        db.session.add_all([sample_report, appt_cancelled, appt_processing])
        db.session.commit()

        print("✅ Sample appointments successfully created in MySQL!")
        print(f"   - 1 Scheduled (Future: {future_date.strftime('%Y-%m-%d %H:%M')})")
        print("   - 1 Completed (Past, with a diagnostic report)")
        print("   - 1 Cancelled")
        print("   - 1 Processing (Currently in Lab)")

if __name__ == "__main__":
    seed_appointments()