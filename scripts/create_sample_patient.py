import sys
import os
from datetime import date
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app, db
from app.models.user import User, Patient

app = create_app('development')

def create_patient():
    with app.app_context():
        email = "patient@example.com"
        user = User(email=email, full_name="John Doe", role="patient")
        user.set_password("patient123")
        db.session.add(user)
        db.session.commit()

        # Create Profile
        profile = Patient(user_id=user.id, phone="1234567890", 
                          dob=date(1990, 1, 1), gender="Male", 
                          blood_group="O+", address="789 Lane, NY")
        db.session.add(profile)
        db.session.commit()
        print("✅ Sample Patient and Profile created!")

if __name__ == "__main__":
    create_patient()