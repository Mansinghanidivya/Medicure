from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required
from app import db
from app.models.user import User
from app.models.lab import Lab, Test
from app.models.appointment import Appointment
from app.forms.lab_forms import LabForm
from app.forms.admin_forms import TestForm, AdminUserForm
from app.utils.decorators import roles_required

admin_bp = Blueprint('admin', __name__)

# --- DASHBOARD ---
@admin_bp.route('/dashboard')
@login_required
@roles_required('admin')
def dashboard():
    lab_count = Lab.query.count()
    test_count = Test.query.count()
    patient_count = User.query.filter_by(role='patient').count()
    appointments = Appointment.query.order_by(Appointment.created_at.desc()).limit(5).all()
    revenue = sum([a.test.price for a in Appointment.query.filter_by(status='Completed').all()])
    
    return render_template('admin/dashboard.html', 
                           lab_count=lab_count, test_count=test_count, 
                           patient_count=patient_count, appointments=appointments,
                           revenue=revenue)

# --- LAB MANAGEMENT ---
@admin_bp.route('/manage-labs')
@login_required
@roles_required('admin')
def manage_labs():
    labs = Lab.query.all()
    return render_template('admin/manage_labs.html', labs=labs)

@admin_bp.route('/add-lab', methods=['GET', 'POST'])
@login_required
@roles_required('admin')
def add_lab():
    form = LabForm()
    if form.validate_on_submit():
        lab = Lab(name=form.name.data, code=form.code.data, location=form.location.data, 
                  address=form.address.data, contact_number=form.contact_number.data)
        db.session.add(lab)
        db.session.commit()
        flash('Laboratory added!', 'success')
        return redirect(url_for('admin.manage_labs'))
    return render_template('admin/add_lab.html', form=form)

# 🔥 THIS FIXES THE BuildError 🔥
@admin_bp.route('/edit-lab/<int:id>', methods=['GET', 'POST'])
@login_required
@roles_required('admin')
def edit_lab(id):
    lab = Lab.query.get_or_404(id)
    form = LabForm(obj=lab) # Pre-fill form with lab data
    if form.validate_on_submit():
        form.populate_obj(lab) # Update lab with new form data
        db.session.commit()
        flash('Laboratory updated!', 'success')
        return redirect(url_for('admin.manage_labs'))
    return render_template('admin/edit_lab.html', form=form, lab=lab)

@admin_bp.route('/delete-lab/<int:id>')
@login_required
@roles_required('admin')
def delete_lab(id):
    lab = Lab.query.get_or_404(id)
    db.session.delete(lab)
    db.session.commit()
    flash('Laboratory deleted!', 'danger')
    return redirect(url_for('admin.manage_labs'))

# --- TEST MANAGEMENT ---
@admin_bp.route('/manage-tests')
@login_required
@roles_required('admin')
def manage_tests():
    tests = Test.query.all()
    return render_template('admin/manage_tests.html', tests=tests)

@admin_bp.route('/add-test', methods=['GET', 'POST'])
@login_required
@roles_required('admin')
def add_test():
    form = TestForm()
    form.lab_id.choices = [(l.id, l.name) for l in Lab.query.all()]
    if form.validate_on_submit():
        test = Test(lab_id=form.lab_id.data, name=form.name.data, category=form.category.data,
                    price=form.price.data, description=form.description.data, preparation=form.preparation.data)
        db.session.add(test)
        db.session.commit()
        flash('Test added!', 'success')
        return redirect(url_for('admin.manage_tests'))
    return render_template('admin/add_test.html', form=form)
# --- USER MANAGEMENT ---

@admin_bp.route('/manage-users')
@login_required
@roles_required('admin')
def manage_users():
    # Fetch all users from the database to show in a list
    all_users = User.query.all()
    return render_template('admin/manage_users.html', users=all_users)

@admin_bp.route('/add-user', methods=['GET', 'POST'])
@login_required
@roles_required('admin')
def add_user():
    form = AdminUserForm()
    if form.validate_on_submit():
        # Check if email already exists
        existing_user = User.query.filter_by(email=form.email.data).first()
        if existing_user:
            flash('Email already registered!', 'danger')
            return render_template('admin/add_user.html', form=form)

        # Create the new user (Technician, Receptionist, or Admin)
        new_user = User(
            full_name=form.full_name.data,
            email=form.email.data,
            role=form.role.data
        )
        new_user.set_password(form.password.data)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash(f'Success! {new_user.full_name} has been added as a {new_user.role}.', 'success')
        return redirect(url_for('admin.manage_users'))
        
    return render_template('admin/add_user.html', form=form)

@admin_bp.route('/delete-user/<int:id>')
@login_required
@roles_required('admin')
def delete_user(id):
    if id == current_user.id:
        flash("You cannot delete your own admin account!", "danger")
        return redirect(url_for('admin.manage_users'))
        
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    flash('User account deleted.', 'info')
    return redirect(url_for('admin.manage_users'))

# --- TEST MANAGEMENT (EDIT/DELETE) ---

@admin_bp.route('/edit-test/<int:id>', methods=['GET', 'POST'])
@login_required
@roles_required('admin')
def edit_test(id):
    test = Test.query.get_or_404(id)
    form = TestForm(obj=test)
    # Re-populate the lab choices dropdown
    form.lab_id.choices = [(l.id, l.name) for l in Lab.query.all()]
    
    if form.validate_on_submit():
        test.lab_id = form.lab_id.data
        test.name = form.name.data
        test.category = form.category.data
        test.price = form.price.data
        test.description = form.description.data
        test.preparation = form.preparation.data
        
        db.session.commit()
        flash('Test details updated successfully!', 'success')
        return redirect(url_for('admin.manage_tests'))
        
    return render_template('admin/edit_test.html', form=form, test=test)

@admin_bp.route('/delete-test/<int:id>')
@login_required
@roles_required('admin')
def delete_test(id):
    test = Test.query.get_or_404(id)
    db.session.delete(test)
    db.session.commit()
    flash('Test has been removed from the system.', 'danger')
    return redirect(url_for('admin.manage_tests'))