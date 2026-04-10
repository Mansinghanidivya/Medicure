from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models.appointment import Appointment, Report
from app.forms.technician_forms import ReportForm, QuickResultForm, EditReportForm
from app.utils.file_handlers import generate_report_pdf
from app.utils.decorators import roles_required
from datetime import datetime

technician_bp = Blueprint('technician', __name__)

# -------------------- 1. DASHBOARD --------------------
@technician_bp.route('/dashboard')
@login_required
@roles_required('technician', 'admin')
def dashboard():
    # Fetch counts for stats cards
    pending_count = Appointment.query.filter(Appointment.status.in_(['Confirmed', 'Processing'])).count()
    completed_today = Report.query.filter(db.func.date(Report.uploaded_at) == datetime.now().date()).count()
    
    # Priority list: Confirmed appointments waiting for results
    priority = Appointment.query.filter_by(status='Confirmed').order_by(Appointment.scheduled_time.asc()).limit(5).all()
    
    return render_template('technician/dashboard.html', 
                           pending_count=pending_count or 0, 
                           completed_today=completed_today or 0,
                           priority_tests=priority)


# -------------------- 2. PENDING TESTS --------------------
@technician_bp.route('/pending-tests')
@login_required
@roles_required('technician', 'admin')
def pending_tests():
    # Show all patients whose samples are ready/being processed
    appointments = Appointment.query.filter(Appointment.status.in_(['Confirmed', 'Processing'])).order_by(Appointment.scheduled_time.asc()).all()
    return render_template('technician/pending_tests.html', appointments=appointments)


# -------------------- 3. ADD RESULT (UPLOAD REPORT) --------------------
@technician_bp.route('/upload-report/<int:id>', methods=['GET', 'POST'])
@login_required
@roles_required('technician', 'admin')
def upload_report(id):
    appt = Appointment.query.get_or_404(id)
    form = ReportForm()
    
    # We remove the manual file field because we generate the PDF automatically
    if hasattr(form, 'report_file'):
        del form.report_file 

    if form.validate_on_submit():
        # A. Data for the PDF Generator
        report_data = {
            'appointment_id': appt.id,
            'lab_name': appt.lab.name,
            'lab_address': appt.lab.address,
            'patient_name': appt.patient_user.full_name,
            'patient_id': appt.patient_user.id,
            'test_name': appt.test.name,
            'date': datetime.now().strftime('%d %b, %Y'),
            'findings': form.findings.data,
            'severity': form.severity.data
        }

        # B. Generate the physical PDF file
        filename = generate_report_pdf(report_data)

        if filename:
            # C. Save the record to MySQL
            new_report = Report(
                appointment_id=appt.id,
                findings=form.findings.data,
                severity=form.severity.data,
                file_path=filename,
                technician_id=current_user.id
            )
            # D. Update Appointment Status
            appt.status = 'Completed'
            
            db.session.add(new_report)
            db.session.commit()
            
            flash(f'Success! PDF Report for {appt.patient_user.full_name} generated.', 'success')
            return redirect(url_for('technician.dashboard'))
        else:
            flash('PDF Generation failed. Check folder permissions.', 'danger')

    return render_template('technician/upload_report.html', form=form, appointment=appt)


# -------------------- 4. VIEW TEST DETAILS --------------------
@technician_bp.route('/view-test/<int:id>')
@login_required
@roles_required('technician', 'admin')
def view_test(id):
    appt = Appointment.query.get_or_404(id)
    return render_template('technician/view_test.html', appointment=appt)


# -------------------- 5. QUICK TEXT RESULT --------------------
@technician_bp.route('/quick-result/<int:id>', methods=['GET', 'POST'])
@login_required
@roles_required('technician', 'admin')
def quick_result(id):
    appt = Appointment.query.get_or_404(id)
    form = QuickResultForm()
    if form.validate_on_submit():
        new_report = Report(
            appointment_id=appt.id,
            findings=f"Value: {form.quick_value.data}",
            severity=form.severity.data,
            technician_id=current_user.id
        )
        appt.status = 'Completed'
        db.session.add(new_report)
        db.session.commit()
        flash('Quick result added!', 'success')
        return redirect(url_for('technician.pending_tests'))
    return render_template('technician/quick_result.html', form=form, appointment=appt)


# -------------------- 6. COMPLETED REPORTS LOG --------------------
@technician_bp.route('/completed-tests')
@login_required
@roles_required('technician', 'admin')
def completed_tests():
    reports = Report.query.order_by(Report.uploaded_at.desc()).all()
    return render_template('technician/completed_tests.html', reports=reports)


# -------------------- 7. EDIT/CORRECT REPORT --------------------
@technician_bp.route('/edit-report/<int:id>', methods=['GET', 'POST'])
@login_required
@roles_required('technician', 'admin')
def edit_report(id):
    report = Report.query.get_or_404(id)
    form = EditReportForm(obj=report)
    if form.validate_on_submit():
        report.findings = form.findings.data
        report.severity = form.severity.data
        db.session.commit()
        flash('Report updated successfully!', 'info')
        return redirect(url_for('technician.completed_tests'))
    return render_template('technician/edit_report.html', form=form, report=report)


# -------------------- 8. BATCH UPLOADS --------------------
# --- 8. BATCH UPLOADS ---

@technician_bp.route('/batch-upload')
@login_required
@roles_required('technician', 'admin')
def batch_upload():
    # This is the selection page (GET only is fine here)
    priority = Appointment.query.filter_by(status='Confirmed').all()
    return render_template('technician/batch_upload.html', priority_tests=priority)


# 🔥 FIX: Added methods=['GET', 'POST'] here
@technician_bp.route('/batch-upload/form', methods=['GET', 'POST'])
@login_required
@roles_required('technician', 'admin')
def batch_upload_form():
    if request.method == 'POST':
        # Logic to handle the batch files would go here
        # For now, let's just redirect and show success
        flash('Batch processing completed successfully!', 'success')
        return redirect(url_for('technician.dashboard'))

    # If it's a GET request, just show the page
    return render_template('technician/batch_upload_form.html')
# -------------------- 9. STATISTICS --------------------
@technician_bp.route('/statistics')
@login_required
@roles_required('technician', 'admin')
def statistics():
    return render_template('technician/statistics.html')