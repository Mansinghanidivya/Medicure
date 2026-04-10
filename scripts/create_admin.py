import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.user import User

app = create_app('development')

def create_admin():
    with app.app_context():
        email = "admin@medicure.com"
        if User.query.filter_by(email=email).first():
            print("⚠️ Admin already exists.")
            return

        admin = User(email=email, full_name="System Administrator", role="admin")
        admin.set_password("admin123") # Change this immediately!
        db.session.add(admin)
        db.session.commit()
        print(f"✅ Admin created! Login: {email} / admin123")

if __name__ == "__main__":
    create_admin()