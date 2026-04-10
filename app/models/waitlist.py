from datetime import datetime
from app import db

class Waitlist(db.Model):
    __tablename__ = 'waitlist'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('tests.id'), nullable=False)
    lab_id = db.Column(db.Integer, db.ForeignKey('labs.id'), nullable=False)
    
    preferred_date = db.Column(db.Date, nullable=False)
    priority = db.Column(db.String(20), default='Normal') # Normal, Urgent, Emergency
    status = db.Column(db.String(20), default='Waiting') # Waiting, Notified, Expired
    added_at = db.Column(db.DateTime, default=datetime.now)