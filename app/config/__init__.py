from .development import DevelopmentConfig
from .production import ProductionConfig
from .testing import TestingConfig

# Dictionary to map environment names to config classes
configs = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}