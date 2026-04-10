import pytest
from app import create_app, db
from app.models.user import User

@pytest.fixture
def app():
    # Use the 'testing' configuration
    app = create_app('testing')
    
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test runner for the app's Click commands."""
    return app.test_cli_runner()

@pytest.fixture
def auth(client):
    """Helper to handle login/logout in tests."""
    class AuthActions:
        def login(self, email='admin@medicure.com', password='password'):
            return client.post('/auth/login', data={'email': email, 'password': password}, follow_redirects=True)
        def logout(self):
            return client.get('/auth/logout')
    return AuthActions()