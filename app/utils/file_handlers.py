import os
import uuid
from flask import current_app, render_template
from xhtml2pdf import pisa

def save_report_file(file_data):
    """Saves a manually uploaded file."""
    if not file_data:
        return None
    
    filename = f"MANUAL_{uuid.uuid4().hex[:8]}_{file_data.filename}"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    
    if not os.path.exists(current_app.config['UPLOAD_FOLDER']):
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
    file_data.save(filepath)
    return filename

def delete_report_file(filename):
    """Deletes a file from the server."""
    if filename:
        filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        if os.path.exists(filepath):
            os.remove(filepath)

def generate_report_pdf(report_data):
    """Generates an official branded PDF."""
    # 1. Render the HTML template
    html_content = render_template('emails/report_pdf_template.html', data=report_data)
    
    # 2. Set filename
    filename = f"REP_{report_data['appointment_id']}_{uuid.uuid4().hex[:6]}.pdf"
    filepath = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
    
    # 3. Create folder if missing
    if not os.path.exists(current_app.config['UPLOAD_FOLDER']):
        os.makedirs(current_app.config['UPLOAD_FOLDER'], exist_ok=True)
        
    # 4. Generate the PDF file
    with open(filepath, "wb") as pdf_file:
        pisa_status = pisa.CreatePDF(html_content, dest=pdf_file)
        
    if pisa_status.err:
        return None
        
    return filename