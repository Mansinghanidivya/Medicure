from app.models.user import User
from app.models.lab import Lab, Test

def test_new_user(app):
    """Test that a user can be created and password hashed."""
    user = User(email='test@example.com', full_name='Test User', role='patient')
    user.set_password('secure123')
    assert user.email == 'test@example.com'
    assert user.check_password('secure123')
    assert not user.check_password('wrongpassword')

def test_lab_creation(app):
    """Test lab and test relationship."""
    from app import db
    lab = Lab(name="Test Lab", code="TL-01", location="Test City", address="123 St")
    db.session.add(lab)
    db.session.commit()
    
    test = Test(lab_id=lab.id, name="Blood Test", price=50.0)
    db.session.add(test)
    db.session.commit()
    
    assert lab.tests.count() == 1
    assert lab.tests[0].name == "Blood Test"