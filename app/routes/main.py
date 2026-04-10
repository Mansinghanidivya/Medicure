from flask import Blueprint, render_template
from app.models.lab import Lab

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    # Fetch labs to show on the homepage
    labs = Lab.query.all()
    return render_template('index.html', labs=labs)

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/contact')
def contact():
    return render_template('contact.html')

# 🔥 ADDED THIS: To fix the 'main.terms' error
@main_bp.route('/terms')
def terms():
    return render_template('terms.html')

# 🔥 ADDED THIS: To fix the 'main.privacy' error
@main_bp.route('/privacy')
def privacy():
    return render_template('privacy.html')

# 🔥 ADDED THIS: To fix the 'main.faq' error
@main_bp.route('/faq')
def faq():
    return render_template('faq.html')