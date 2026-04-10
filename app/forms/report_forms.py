from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import TextAreaField, SubmitField, SelectField
from wtforms.validators import DataRequired

class ReportUploadForm(FlaskForm):
    findings = TextAreaField('Diagnostic Findings/Observations', validators=[DataRequired()])
    severity = SelectField('Result Level', choices=[('Normal', 'Normal'), ('Abnormal', 'Abnormal'), ('Critical', 'Critical')])
    report_file = FileField('Upload PDF Report', validators=[
        FileRequired(),
        FileAllowed(['pdf'], 'PDFs only!')
    ])
    submit = SubmitField('Finalize & Upload Report')