import os
from datetime import timedelta

class DefaultConfig:
    # Basic Flask Settings
    SECRET_KEY = os.environ.get('SECRET_KEY', 'medicure-dev-secret-key-778899')
    
    # SQLAlchemy Settings
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Upload Settings
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'app', 'static', 'uploads', 'reports')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max upload size
    
    # Appointment Settings
    SLOT_DURATION_MINUTES = 30
    LAB_OPENING_TIME = "08:00"
    LAB_CLOSING_TIME = "20:00"
    
    # Mail Settings (Generic)
    MAIL_SUBJECT_PREFIX = '[MediCure]'
    MAIL_SENDER = 'MediCure Admin <admin@medicure.com>'