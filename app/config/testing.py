from .default import DefaultConfig

class TestingConfig(DefaultConfig):
    TESTING = True
    # Use an in-memory database for speed during testing
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    WTF_CSRF_ENABLED = False  # Disable CSRF for easier form testing