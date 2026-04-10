import sys
import os
from datetime import datetime

# Add the root directory to sys.path to find the 'app' package
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import create_app, db
from app.models.lab import Lab, Test

app = create_app('development')

def seed_labs_and_tests():
    with app.app_context():
        # 1. Create Labs
        lab1 = Lab(name="City Central Diagnostics", code="CCD-01", 
                   location="Downtown", address="123 Health St, NY", 
                   contact_number="555-0101")
        lab2 = Lab(name="Metro Scan & Lab", code="MSL-02", 
                   location="Uptown", address="456 Medical Blvd, NY", 
                   contact_number="555-0202")
        
        db.session.add_all([lab1, lab2])
        db.session.commit()

        # 2. Create Tests for Lab 1
        t1 = Test(lab_id=lab1.id, name="Complete Blood Count (CBC)", 
                  category="Hematology", price=45.00, 
                  preparation="No fasting required.")
        t2 = Test(lab_id=lab1.id, name="Lipid Profile", 
                  category="Biochemistry", price=60.00, 
                  preparation="12 hours fasting required.")
        
        # 3. Create Tests for Lab 2
        t3 = Test(lab_id=lab2.id, name="Chest X-Ray", 
                  category="Radiology", price=120.00, 
                  preparation="Remove all jewelry.")
        
        db.session.add_all([t1, t2, t3])
        db.session.commit()
        print("✅ Labs and Tests seeded successfully!")

if __name__ == "__main__":
    seed_labs_and_tests()