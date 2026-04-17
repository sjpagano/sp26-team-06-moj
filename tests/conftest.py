import pytest
from app import create_app
from app.config import TestConfig
from app.models import db as _db, User, Joke


@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        _db.create_all()
        yield app
        _db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def seed_user(app):
    with app.app_context():
        user = User(username='alice')
        user.set_password('correctpassword')
        _db.session.add(user)
        _db.session.commit()
        return user


@pytest.fixture
def seed_joke(app, seed_user):
    with app.app_context():
        joke = Joke(text="Test joke", author=seed_user)
        _db.session.add(joke)
        _db.session.commit()
        return joke


@pytest.fixture
def authenticated_client(client, seed_user, seed_joke):
    client.post(
        '/api/v1/auth/login',
        json={'username': 'alice', 'password': 'correctpassword'}
    )
    return client


@pytest.fixture
def sample_joke(app):
    with app.app_context():
        joke = Joke(text="Why did the chicken cross the road?")
        _db.session.add(joke)
        _db.session.commit()
        return joke
