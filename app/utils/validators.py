from wtforms.validators import ValidationError
from app.models.user import User

def check_email_exists(form, field):
    """Checks if email is already registered in the database."""
    if User.query.filter_by(email=field.data).first():
        raise ValidationError('Email already registered. Please login.')

def check_phone_format(form, field):
    """Simple check for phone digit count."""
    if not field.data.isdigit() or len(field.data) < 10:
        raise ValidationError('Invalid phone number format.')