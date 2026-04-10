from flask import request

def setup_security_headers(app):
    @app.after_request
    def add_security_headers(response):
        # Prevent Clickjacking
        response.headers['X-Frame-Options'] = 'SAMEORIGIN'
        # Prevent MIME-sniffing
        response.headers['X-Content-Type-Options'] = 'nosniff'
        # Enable XSS protection in older browsers
        response.headers['X-XSS-Protection'] = '1; mode=block'
        # Strict Transport Security (HSTS) - Only for HTTPS
        # response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        
        # Prevent caching of sensitive medical reports
        if 'reports' in request.path:
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0'
        
        return response