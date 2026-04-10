from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, DecimalField, SelectField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class TestForm(FlaskForm):
    # This choice list will be populated dynamically in the route
    lab_id = SelectField('Assign to Laboratory', coerce=int, validators=[DataRequired()])
    name = StringField('Test Name', validators=[DataRequired()])
    category = StringField('Category (e.g., Blood, Radiology)')
    price = DecimalField('Price ($)', places=2, validators=[DataRequired()])
    description = TextAreaField('Description')
    preparation = TextAreaField('Patient Preparation (Instructions)')
    submit = SubmitField('Save Test')

class AdminUserForm(FlaskForm):
    full_name = StringField('Full Name', validators=[DataRequired()])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    role = SelectField('Role', choices=[
        ('admin', 'Administrator'),
        ('receptionist', 'Receptionist'),
        ('technician', 'Lab Technician')
    ], validators=[DataRequired()])
    submit = SubmitField('Create Staff Account')