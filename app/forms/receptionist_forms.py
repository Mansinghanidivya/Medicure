from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, DateTimeLocalField, SubmitField
from wtforms.validators import DataRequired, Email

class WalkInBookingForm(FlaskForm):
    # Patient Info
    full_name = StringField('Patient Full Name', validators=[DataRequired()])
    email = StringField('Email Address', validators=[DataRequired(), Email()])
    
    # 🔥 CHANGED NAMES HERE TO MATCH HTML
    lab = SelectField('Laboratory', coerce=int, validators=[DataRequired()])
    test = SelectField('Diagnostic Test', coerce=int, validators=[DataRequired()])
    
    scheduled_time = DateTimeLocalField('Appointment Time', format='%Y-%m-%dT%H:%M', validators=[DataRequired()])
    submit = SubmitField('Register & Book Appointment')