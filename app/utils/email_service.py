from flask_mail import Message
from flask import render_template, current_app
from app import mail # This will be initialized in app/__init__.py

def send_email(subject, recipient, template, **kwargs):
    """Generic function to send HTML emails."""
    msg = Message(
        subject=f"{current_app.config.get('MAIL_SUBJECT_PREFIX', '[MediCure]')} {subject}",
        sender=current_app.config.get('MAIL_DEFAULT_SENDER'),
        recipients=[recipient]
    )
    msg.html = render_template(template, **kwargs)
    
    try:
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Email error: {e}")
        return False

def notify_report_ready(user, appointment):
    """Specific helper for report notifications."""
    return send_email(
        "Your Diagnostic Report is Ready",
        user.email,
        "emails/report_ready.html",
        user=user,
        appointment=appointment
    )