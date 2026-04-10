from app import db

class Lab(db.Model):
    __tablename__ = 'labs'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    code = db.Column(db.String(20), unique=True, nullable=False)
    location = db.Column(db.String(100), nullable=False)
    address = db.Column(db.Text, nullable=False)
    contact_number = db.Column(db.String(20))
    is_active = db.Column(db.Boolean, default=True)
    
    # Handshake with Test and Appointment
    tests = db.relationship('Test', back_populates='lab', lazy='dynamic', cascade="all, delete-orphan")
    appointments = db.relationship('Appointment', back_populates='lab', lazy='dynamic')

class Test(db.Model):
    __tablename__ = 'tests'
    id = db.Column(db.Integer, primary_key=True)
    lab_id = db.Column(db.Integer, db.ForeignKey('labs.id', ondelete='CASCADE'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50)) 
    price = db.Column(db.Numeric(10, 2), nullable=False) 
    description = db.Column(db.Text)
    preparation = db.Column(db.Text) 
    is_available = db.Column(db.Boolean, default=True)

    # Handshake with Lab and Appointment
    lab = db.relationship('Lab', back_populates='tests')
    test_appointments = db.relationship('Appointment', back_populates='test', lazy='dynamic')