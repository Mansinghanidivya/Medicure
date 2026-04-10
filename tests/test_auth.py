def test_register_patient(client, app):
    """Test that a patient can register via the web form."""
    response = client.post('/auth/register', data={
        'full_name': 'New Patient',
        'email': 'new@example.com',
        'password': 'password123',
        'confirm_password': 'password123'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Registration successful" in response.data

def test_login_logout(client, auth, app):
    """Test login and logout functionality."""
    # Create a user first
    from app import db
    from app.models.user import User
    u = User(email='admin@medicure.com', role='admin', full_name='Admin')
    u.set_password('password')
    db.session.add(u)
    db.session.commit()

    # Test Login
    response = auth.login()
    assert b"Dashboard" in response.data

    # Test Logout
    response = auth.logout()
    assert b"Login" in response.data