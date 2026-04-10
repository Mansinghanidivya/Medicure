import random
import string
from datetime import datetime

def generate_lab_code(lab_name):
    """Generates a unique lab code like LAB-NYC-X123."""
    prefix = "".join([word[0] for word in lab_name.split()]).upper()
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"{prefix}-{random_str}"

def format_currency(value):
    """Formats float/decimal to $XX.XX."""
    return f"${value:,.2f}"

def get_today():
    """Returns today's date for MySQL queries."""
    return datetime.utcnow().date()