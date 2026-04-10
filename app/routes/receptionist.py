from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app import db
from app.models.user import User, Patient
from app.models.lab import Lab, Test
from app.models.appointment import Appointment
from app.models.waitlist import Waitlist
from app.forms.receptionist_forms import WalkInBookingForm
from app.utils.decorators import roles_required
from datetime import datetime

receptionist_bp = Blueprint('receptionist', __name__)

# -------------------- 1. DASHBOARD --------------------
@receptionist_bp.route('/dashboard')
@login_required
@roles_required('receptionist', 'admin')
def dashboard():
    today = datetime.now().date()
    
    # Fetch data for stats cards
    today_appts = Appointment.query.filter(db.func.date(Appointment.scheduled_time) == today).all()
    
    stats = {
        'today_count': len(today_appts),
        'pending_checkins': len([a for a in today_appts if a.status == 'Scheduled']),
        'completed_today': len([a for a in today_appts if a.status == 'Completed']),
        'waitlist_count': Waitlist.query.filter_by(status='Waiting').count(),
        # Fetch next 5 upcoming appointments for the dashboard table
        'next_appointments': Appointment.query.filter(
            db.func.date(Appointment.scheduled_time) == today,
            Appointment.status == 'Scheduled'
        ).order_by(Appointment.scheduled_time.asc()).limit(5).all()
    }
    
    return render_template('receptionist/dashboard.html', **stats)


# -------------------- 2. WALK-IN BOOKING --------------------
@receptionist_bp.route('/walkin-booking', methods=['GET', 'POST'])
@login_required
@roles_required('receptionist', 'admin')
def walkin_booking():
    form = WalkInBookingForm()
    
    # Populate dropdowns from database
    form.lab.choices = [(l.id, l.name) for l in Lab.query.filter_by(is_active=True).all()]
    form.test.choices = [(t.id, f"{t.name} (${t.price})") for t in Test.query.filter_by(is_available=True).all()]

    if form.validate_on_submit():
        # Check if user exists, if not create them
        user = User.query.filter_by(email=form.email.data).first()
        if not user:
            user = User(full_name=form.full_name.data, email=form.email.data, role='patient')
            user.set_password('welcome123') # Default password
            db.session.add(user)
            db.session.commit()
            
            # Create the required patient profile
            profile = Patient(user_id=user.id)
            db.session.add(profile)
            db.session.commit()

        # Create the Appointment
        new_appt = Appointment(
            patient_id=user.id,
            lab_id=form.lab.data,
            test_id=form.test.data,
            scheduled_time=form.scheduled_time.data,
            status='Confirmed' # Walk-ins are usually immediate
        )
        db.session.add(new_appt)
        db.session.commit()
        
        flash(f'Successfully booked {user.full_name} for a walk-in!', 'success')
        return redirect(url_for('receptionist.dashboard'))

    return render_template('receptionist/walkin_booking.html', form=form)


# -------------------- 3. TODAY'S SCHEDULE --------------------
@receptionist_bp.route('/today-schedule')
@login_required
@roles_required('receptionist', 'admin')
def today_schedule():
    today = datetime.now().date()
    labs = Lab.query.all()
    
    # This prepares the data for today_schedule.html
    for lab in labs:
        lab.today_appointments = Appointment.query.filter_by(lab_id=lab.id).filter(
            db.func.date(Appointment.scheduled_time) == today
        ).order_by(Appointment.scheduled_time.asc()).all()

    return render_template('receptionist/today_schedule.html', 
                           labs=labs, 
                           today_date=today.strftime('%d %b, %Y'))


# -------------------- 4. MANAGE APPOINTMENTS --------------------
@receptionist_bp.route('/manage-appointments')
@login_required
@roles_required('receptionist', 'admin')
def manage_appointments():
    # Fetch all for the master list
    all_appts = Appointment.query.order_by(Appointment.scheduled_time.desc()).all()
    return render_template('receptionist/manage_appointments.html', appointments=all_appts)


# -------------------- 5. VIEW/EDIT APPOINTMENT --------------------
@receptionist_bp.route('/appointment/<int:id>')
@login_required
@roles_required('receptionist', 'admin')
def view_appointment(id):
    # Fetch the appointment
    appt = Appointment.query.get_or_404(id)
    
    # DEBUG: Print to terminal to see what's inside
    print(f"DEBUG: Viewing Appointment #{appt.id}")
    print(f"DEBUG: Patient: {appt.patient_user.full_name if appt.patient_user else 'MISSING'}")
    
    return render_template('receptionist/view_appointment.html', appointment=appt)

# -------------------- 6. WAITLIST MANAGEMENT --------------------
@receptionist_bp.route('/waitlist')
@login_required
@roles_required('receptionist', 'admin')
def waitlist():
    # Fetch patients waiting for a slot
    entries = Waitlist.query.order_by(Waitlist.priority.desc()).all()
    return render_template('receptionist/waitlist.html', waitlist_entries=entries)


# -------------------- STATUS UPDATES --------------------
@receptionist_bp.route('/update-status/<int:id>', methods=['POST'])
@login_required
def update_status(id):
    appt = Appointment.query.get_or_404(id)
    new_status = request.form.get('status') # Confirmed, Cancelled, etc.
    if new_status:
        appt.status = new_status
        db.session.commit()
        flash(f"Status of Appointment #{id} updated to {new_status}.", "success")
    return redirect(url_for('receptionist.dashboard'))