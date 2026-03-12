# app/config.py

class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"  # in-memory DB for tests
    SQLALCHEMY_TRACK_MODIFICATIONS = False