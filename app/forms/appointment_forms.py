from flask_wtf import FlaskForm
from wtforms import SelectField, DateTimeLocalField, SubmitField
from wtforms.validators import DataRequired

class AppointmentForm(FlaskForm):
    # We only need the patient to pick the TIME and the COLLECTION METHOD
    scheduled_time = DateTimeLocalField('Preferred Date & Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    
    # We MUST define choices here so they are never "None"
    collection_type = SelectField('Sample Collection', choices=[
        ('Lab', 'Visit Laboratory'),
        ('Home', 'Home Sample Collection')
    ], validators=[DataRequired()])
    
    submit = SubmitField('Confirm Booking')