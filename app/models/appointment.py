from datetime import datetime
from app import db

class Appointment(db.Model):
    __tablename__ = 'appointments'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    lab_id = db.Column(db.Integer, db.ForeignKey('labs.id'), nullable=False)
    test_id = db.Column(db.Integer, db.ForeignKey('tests.id'), nullable=False)
    
    scheduled_time = db.Column(db.DateTime, nullable=False, index=True)
    status = db.Column(db.String(20), default='Scheduled') 
    collection_type = db.Column(db.String(20), default='Lab') 
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # THE MASTER HANDSHAKES
    test = db.relationship('Test', back_populates='test_appointments')
    lab = db.relationship('Lab', back_populates='appointments')
    patient_user = db.relationship('User', back_populates='appointments')

    report = db.relationship('Report', backref='appointment', uselist=False, cascade="all, delete-orphan")

class Report(db.Model):
    __tablename__ = 'reports'
    id = db.Column(db.Integer, primary_key=True)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id', ondelete='CASCADE'), nullable=False)
    file_path = db.Column(db.String(255), nullable=True) 
    findings = db.Column(db.Text, nullable=True) 
    severity = db.Column(db.String(20), default='Normal') 
    technician_id = db.Column(db.Integer, db.ForeignKey('users.id')) 
    uploaded_at = db.Column(db.DateTime, default=datetime.utcnow)