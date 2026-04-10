from flask import jsonify
from app.routes import api_bp
from app.models.lab import Test

@api_bp.route('/get-tests/<int:lab_id>')
def get_tests(lab_id):
    tests = Test.query.filter_by(lab_id=lab_id, is_available=True).all()
    return jsonify([{'id': t.id, 'name': t.name, 'price': str(t.price)} for t in tests])