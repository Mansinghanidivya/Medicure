from .default import DefaultConfig
import os
class DevelopmentConfig(DefaultConfig):
    DEBUG = True
    # Change the password here to match your MySQL password
    SQLALCHEMY_DATABASE_URI = os.environ.get('DEV_DATABASE_URL') or \
        'mysql+pymysql://root:root@localhost/medicure_db'