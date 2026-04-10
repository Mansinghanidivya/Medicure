from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app import db
from app.models.user import User, Patient
from app.models.lab import Lab, Test
from app.models.appointment import Appointment, Report
from app.models.waitlist import Waitlist
from app.forms.patient_forms import PatientProfileForm
from app.forms.appointment_forms import AppointmentForm
from app.middleware.auth_middleware import roles_required
from datetime import datetime

patient_bp = Blueprint('patient', __name__)

# -------------------- DASHBOARD --------------------
@patient_bp.route('/dashboard')
@login_required
@roles_required('patient')
def dashboard():
    # If the user hasn't filled out their medical profile yet, warn them
    if not current_user.patient_profile:
        flash("Please complete your medical profile to enable all features.", "warning")
    
    # Get the 3 most recent upcoming appointments
    upcoming = Appointment.query.filter(
        Appointment.patient_id == current_user.id,
        Appointment.status.in_(['Scheduled', 'Confirmed', 'Processing']),
        Appointment.scheduled_time >= datetime.utcnow()
    ).order_by(Appointment.scheduled_time.asc()).limit(3).all()
    
    # Get the 5 most recent test reports
    recent_reports = Report.query.join(Appointment).filter(
        Appointment.patient_id == current_user.id
    ).order_by(Report.uploaded_at.desc()).limit(5).all()
                        
    return render_template('patient/dashboard.html', 
                           upcoming=upcoming, 
                           recent_reports=recent_reports)


# -------------------- PROFILE MANAGEMENT --------------------
@patient_bp.route('/profile/complete', methods=['GET', 'POST'])
@login_required
@roles_required('patient')
def complete_profile():
    form = PatientProfileForm()
    patient = current_user.patient_profile
    
    if form.validate_on_submit():
        if not patient:
            patient = Patient(user_id=current_user.id)
            db.session.add(patient)
        
        patient.phone = form.phone.data
        patient.dob = form.dob.data
        patient.gender = form.gender.data
        patient.blood_group = form.blood_group.data
        patient.address = form.address.data
        
        db.session.commit()
        flash("Medical profile updated successfully!", "success")
        return redirect(url_for('patient.dashboard'))
    
    # Pre-fill the form if the data already exists in MySQL
    if patient:
        form.phone.data = patient.phone
        form.dob.data = patient.dob
        form.gender.data = patient.gender
        form.blood_group.data = patient.blood_group
        form.address.data = patient.address
        
    return render_template('patient/complete_profile.html', form=form)


# -------------------- SEARCH & BROWSE --------------------
@patient_bp.route('/labs')
@login_required
@roles_required('patient')
def search_labs():
    # Get all active labs to show on the search page
    labs = Lab.query.filter_by(is_active=True).all()
    return render_template('patient/search_labs.html', labs=labs)


@patient_bp.route('/lab/<int:id>')
@login_required
@roles_required('patient')
def view_lab(id):
    lab = Lab.query.get_or_404(id)
    # Get all available tests for this specific lab
    tests = Test.query.filter_by(lab_id=id, is_available=True).all()
    return render_template('patient/view_lab.html', lab=lab, tests=tests)


# -------------------- BOOKING LOGIC --------------------
@patient_bp.route('/book/<int:lab_id>/<int:test_id>', methods=['GET', 'POST'])
@login_required
@roles_required('patient')
def book_test(lab_id, test_id):
    # Ensure profile is filled before allowing booking
    if not current_user.patient_profile:
        flash("You must complete your medical profile before booking.", "danger")
        return redirect(url_for('patient.complete_profile'))

    lab = Lab.query.get_or_404(lab_id)
    test = Test.query.get_or_404(test_id)
    form = AppointmentForm()
    
    if form.validate_on_submit():
        # Conflict Detection: Check if this specific time is already taken at this lab
        conflict = Appointment.query.filter_by(
            lab_id=lab_id, 
            scheduled_time=form.scheduled_time.data
        ).filter(Appointment.status != 'Cancelled').first()

        if conflict:
            flash("This time slot is already booked. Please choose a different time.", "warning")
            return render_template('patient/book_test.html', form=form, lab=lab, test=test)

        # Create new appointment in MySQL
        new_appt = Appointment(
            patient_id=current_user.id,
            lab_id=lab.id,
            test_id=test.id,
            scheduled_time=form.scheduled_time.data,
            collection_type=form.collection_type.data,
            status='Scheduled'
        )
        db.session.add(new_appt)
        db.session.commit()
        
        flash(f"Success! Your {test.name} has been scheduled.", "success")
        return redirect(url_for('patient.appointments'))

    return render_template('patient/book_test.html', form=form, lab=lab, test=test)


# -------------------- VIEWING RECORDS --------------------
@patient_bp.route('/my-appointments')
@login_required
@roles_required('patient')
def appointments():
    # List all appointments for this patient
    all_appts = Appointment.query.filter_by(patient_id=current_user.id)\
                .order_by(Appointment.scheduled_time.desc()).all()
    return render_template('patient/appointments.html', appointments=all_appts)


@patient_bp.route('/appointment/<int:id>')
@login_required
@roles_required('patient')
def view_appointment(id):
    appointment = Appointment.query.get_or_404(id)
    # Security: Don't let patients see other people's appointments
    if appointment.patient_id != current_user.id:
        abort(403)
    return render_template('patient/view_appointment.html', appointment=appointment)


@patient_bp.route('/reports')
@login_required
@roles_required('patient')
def reports():
    # Show all diagnostic reports for the logged-in patient
    patient_reports = Report.query.join(Appointment).filter(
        Appointment.patient_id == current_user.id
    ).order_by(Report.uploaded_at.desc()).all()
    return render_template('patient/reports.html', reports=patient_reports)


@patient_bp.route('/report/view/<int:id>')
@login_required
@roles_required('patient')
def view_report(id):
    report = Report.query.get_or_404(id)
    # Security: Don't let patients see other people's reports
    if report.appointment.patient_id != current_user.id:
        abort(403)
    return render_template('patient/view_report.html', report=report)