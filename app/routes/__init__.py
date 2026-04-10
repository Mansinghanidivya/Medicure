from flask import Blueprint

# Define all Blueprints
auth_bp = Blueprint('auth', __name__)
main_bp = Blueprint('main', __name__)
admin_bp = Blueprint('admin', __name__)
patient_bp = Blueprint('patient', __name__)
receptionist_bp = Blueprint('receptionist', __name__)
technician_bp = Blueprint('technician', __name__)
api_bp = Blueprint('api', __name__)
errors_bp = Blueprint('errors', __name__)

# Import routes to register them with blueprints
from . import auth, main, admin, patient, receptionist, technician, api, errors
