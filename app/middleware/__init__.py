from .security_middleware import setup_security_headers
from .request_middleware import setup_request_logging

def register_middleware(app):
    """
    Hooks all middleware into the Flask application factory.
    """
    setup_security_headers(app)
    setup_request_logging(app)
    
    # You can add more global middleware hooks here
    return app