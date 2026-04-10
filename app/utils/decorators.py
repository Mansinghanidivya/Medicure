from functools import wraps
from flask import abort
from flask_login import current_user

def roles_required(*roles):
    """
    Ensures the logged-in user has one of the required roles.
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            # 1. Check if user is logged in
            if not current_user.is_authenticated:
                return abort(401)
            
            # 2. Check if their role is in the allowed list
            if current_user.role not in roles:
                return abort(403)
            
            # 3. Everything is okay, run the actual route function
            return f(*args, **kwargs)
            
        # 🔥 CRITICAL: Must return the inner function
        return decorated_function
        
    # 🔥 CRITICAL: Must return the decorator itself
    return decorator