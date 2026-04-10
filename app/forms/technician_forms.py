from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed, FileRequired
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired

class ReportForm(FlaskForm):
    findings = TextAreaField('Detailed Findings/Observations', validators=[DataRequired()])
    severity = SelectField('Result Level', choices=[
        ('Normal', 'Normal'),
        ('Abnormal', 'Abnormal'),
        ('Critical', 'Critical')
    ], validators=[DataRequired()])
    # File upload for PDF
    report_file = FileField('Upload Official PDF Report', validators=[
        FileRequired(),
        FileAllowed(['pdf'], 'Only PDF documents are allowed!')
    ])
    submit = SubmitField('Finalize and Publish Report')

class QuickResultForm(FlaskForm):
    # For fast text-only entry (e.g., "Glucose: 110 mg/dL")
    quick_value = StringField('Result Value', validators=[DataRequired()])
    severity = SelectField('Level', choices=[
        ('Normal', 'Normal'),
        ('Abnormal', 'Abnormal'),
        ('Critical', 'Critical')
    ])
    submit = SubmitField('Submit Quick Result')

class EditReportForm(ReportForm):
    # Inherits everything from ReportForm, but makes the file optional
    report_file = FileField('Replace PDF Report (Optional)', validators=[
        FileAllowed(['pdf'], 'Only PDF documents are allowed!')
    ])
    submit = SubmitField('Update Report')