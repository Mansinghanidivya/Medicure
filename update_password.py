import os
from app import create_app, db
from app.models.user import User
from werkzeug.security import generate_password_hash

# 1. Initialize the App
app = create_app('development')

def update_system_credentials():
    """
    Updates the passwords for the Admin, Technician, and Receptionist
    using the correct Flask-compatible encryption.
    """
    # Dictionary of Email: New Password
    credentials = {
        "admin@medicure.com": "admin@123",
        "labtech@medicure.com": "lab@123",
        "frontdesk@medicure.com": "reception@123",
        "patient@example.com": "patient@123"
    }

    with app.app_context():
        print("Connecting to database...")
        
        for email, password in credentials.items():
            # Find the user by email
            user = User.query.filter_by(email=email).first()
            
            if user:
                # Encrypt and update the password
                user.set_password(password)
                print(f"SUCCESS: Updated password for {user.full_name} ({email})")
            else:
                print(f"WARNING: User {email} not found. Skipping...")

        # Save all changes to MySQL
        db.session.commit()
        print("\nALL PASSWORDS HAVE BEEN UPDATED SUCCESSFULLY!")

if __name__ == "__main__":
    update_system_credentials()