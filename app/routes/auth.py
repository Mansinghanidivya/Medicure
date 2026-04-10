from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, login_required, current_user
from app.models.user import User, Patient
from app.forms.auth_forms import LoginForm, PatientRegistrationForm, ForgotPasswordForm, ResetPasswordForm
from app import db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
        
    form = LoginForm()
    if form.validate_on_submit():
        print(f"--- Login Attempt: {form.email.data} ---")
        user = User.query.filter_by(email=form.email.data).first()
        
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            print(f"Login Success: {user.full_name} (Role: {user.role})")
            
            # Role-Based Redirection
            if user.role == 'admin':
                return redirect(url_for('admin.dashboard'))
            elif user.role == 'patient':
                return redirect(url_for('patient.dashboard'))
            elif user.role == 'receptionist':
                return redirect(url_for('receptionist.dashboard'))
            elif user.role == 'technician':
                return redirect(url_for('technician.dashboard'))
            
            return redirect(url_for('main.index'))
        else:
            print("Login Failed: Invalid credentials")
            flash('Invalid email or password.', 'danger')
    
    return render_template('auth/login.html', form=form)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register_patient():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
    form = PatientRegistrationForm()
    if form.validate_on_submit():
        user = User(full_name=form.full_name.data, email=form.email.data, role='patient')
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        # Create empty profile
        profile = Patient(user_id=user.id)
        db.session.add(profile)
        db.session.commit()
        flash('Account created! Please login.', 'success')
        return redirect(url_for('auth.login'))
    return render_template('auth/register_patient.html', form=form)

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Logged out.', 'info')
    return redirect(url_for('main.index'))

@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    form = ForgotPasswordForm()
    return render_template('auth/forgot_password.html', form=form)

@auth_bp.route('/reset-password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    form = ResetPasswordForm()
    return render_template('auth/reset_password.html', form=form)