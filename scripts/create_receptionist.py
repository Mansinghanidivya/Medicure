# Save as create_receptionist.py (similar logic for technician)
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from app import create_app, db
from app.models.user import User

app = create_app('development')

def create_staff(role_name, email):
    with app.app_context():
        if User.query.filter_by(email=email).first():
            print(f"⚠️ {role_name} already exists.")
            return
        user = User(email=email, full_name=f"Standard {role_name}", role=role_name.lower())
        user.set_password("staff123")
        db.session.add(user)
        db.session.commit()
        print(f"✅ {role_name} created: {email}")

if __name__ == "__main__":
    create_staff("Receptionist", "frontdesk@medicure.com")
    # You can call this twice or make a separate script for Technician
    create_staff("Technician", "labtech@medicure.com")