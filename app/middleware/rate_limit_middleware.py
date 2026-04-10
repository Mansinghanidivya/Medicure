from functools import wraps
from flask import request, abort
import time

# Dictionary to store IP request timestamps: {ip: [timestamp1, timestamp2]}
_rate_limit_store = {}

def rate_limit(limit=5, period=60):
    """
    Simple rate limiting.
    limit: Max requests allowed
    period: Time window in seconds
    """
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            ip = request.remote_addr
            now = time.time()
            
            if ip not in _rate_limit_store:
                _rate_limit_store[ip] = []
            
            # Remove timestamps outside the current window
            _rate_limit_store[ip] = [t for t in _rate_limit_store[ip] if now - t < period]
            
            if len(_rate_limit_store[ip]) >= limit:
                abort(429)  # Too Many Requests
            
            _rate_limit_store[ip].append(now)
            return f(*args, **kwargs)
        return decorated_function
    return decorator