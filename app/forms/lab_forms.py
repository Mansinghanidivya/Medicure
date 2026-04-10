from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Length

class LabForm(FlaskForm):
    name = StringField('Laboratory Name', validators=[DataRequired(), Length(max=100)])
    code = StringField('Lab Code (e.g., CCD-01)', validators=[DataRequired(), Length(max=20)])
    location = StringField('Location/City', validators=[DataRequired(), Length(max=100)])
    address = TextAreaField('Full Address', validators=[DataRequired()])
    contact_number = StringField('Contact Number', validators=[DataRequired()])
    is_active = BooleanField('Laboratory is Active', default=True)
    submit = SubmitField('Save Laboratory')