from .default import DefaultConfig
import os

class ProductionConfig(DefaultConfig):
    DEBUG = False
    # Use MySQL for production
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')
    
    SQLALCHEMY_ENGINE_OPTIONS = {
        "pool_recycle": 280,
        "pool_pre_ping": True,
    }