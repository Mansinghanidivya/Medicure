import time
import logging
from flask import request, g

# Configure logger
logger = logging.getLogger('medicure.requests')

def setup_request_logging(app):
    
    @app.before_request
    def start_timer():
        # Mark the start time on the temporary notepad (g)
        g.start_time = time.time()

    @app.after_request
    def log_request(response):
        # 1. Skip logging for static files (images, css) to keep logs clean
        if request.path.startswith('/static'):
            return response

        # 2. 🔥 THE FIX: Use .get() to avoid the AttributeError
        # If start_time doesn't exist, we use the current time (duration will be 0)
        start_time = getattr(g, 'start_time', time.time())
        duration = time.time() - start_time

        # 3. Write to the log
        logger.info(
            f"Method: {request.method} | Path: {request.path} | "
            f"Status: {response.status_code} | Duration: {duration:.4f}s"
        )
        
        return response