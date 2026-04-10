import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_mail import Mail
from flask_wtf.csrf import CSRFProtect

# Initialize Extensions (Global objects)
db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
mail = Mail()
csrf = CSRFProtect()

def create_app(config_name='development'):
    """
    Application Factory for MediCure.
    Initializes Flask app, extensions, and registers all modules.
    """
    app = Flask(__name__)

    # 1. Load Configuration
    from app.config import configs
    app.config.from_object(configs.get(config_name, configs['default']))

    # 2. Initialize Extensions with app instance
    db.init_app(app)
    migrate.init_app(app, db)
    mail.init_app(app)
    csrf.init_app(app)
    
    # 3. Configure Login Manager
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'
    login_manager.session_protection = "strong"

    # 4. Register Middleware
    from app.middleware import register_middleware
    register_middleware(app)

    # 5. Register Blueprints (Routes)
    from app.routes.main import main_bp
    from app.routes.auth import auth_bp
    from app.routes.admin import admin_bp
    from app.routes.patient import patient_bp
    from app.routes.receptionist import receptionist_bp
    from app.routes.technician import technician_bp
    from app.routes.errors import errors_bp
    from app.routes.api import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(patient_bp, url_prefix='/patient')
    app.register_blueprint(receptionist_bp, url_prefix='/receptionist')
    app.register_blueprint(technician_bp, url_prefix='/technician')
    app.register_blueprint(errors_bp)
    app.register_blueprint(api_bp, url_prefix='/api/v1')
    # 5. Register Blueprints (Routes)
   

    # 6. Global Template Context Processors
    # This makes 'now' available in all HTML templates for copyright dates etc.
    @app.context_processor
    def inject_now():
        from datetime import datetime
        return {'now': datetime.utcnow()}
# 7. Create Upload Folders if they don't exist
    upload_folders = ['uploads/patient_docs', 'uploads/test_results']
    for folder in upload_folders:
        os.makedirs(os.path.join(app.root_path, folder), exist_ok=True)

    return app  