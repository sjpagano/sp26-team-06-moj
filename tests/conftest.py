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
def admin_user(app):
    with app.app_context():
        user = User(username='admin_alice', role='admin')
        user.set_password('adminpass123')
        _db.session.add(user)
        _db.session.commit()
        yield user
        _db.session.rollback()


@pytest.fixture
def regular_user(app):
    with app.app_context():
        user = User(username='regular_bob', role='user')
        user.set_password('userpass123')
        _db.session.add(user)
        _db.session.commit()
        yield user
        _db.session.rollback()


@pytest.fixture
def admin_client(client, admin_user):
    client.post(
        '/api/v1/auth/login',
        json={'username': 'admin_alice', 'password': 'adminpass123'}
    )
    return client


@pytest.fixture
def regular_client(client, regular_user):
    client.post(
        '/api/v1/auth/login',
        json={'username': 'regular_bob', 'password': 'userpass123'}
    )
    return client


@pytest.fixture
def sample_joke(app, regular_user):
    with app.app_context():
        joke = Joke(
            text="Why did the parrot join the Ministry?",
            submitted_by=regular_user.id,
            flagged=False
        )
        _db.session.add(joke)
        _db.session.commit()
        yield joke


@pytest.fixture
def sample_jokes(app, admin_user):
    with app.app_context():
        j1 = Joke(text='joke1', submitted_by=admin_user.id, flagged=False)
        j2 = Joke(text='joke2', submitted_by=admin_user.id, flagged=True)
        j3 = Joke(text='joke3', submitted_by=admin_user.id, flagged=False)
        _db.session.add_all([j1, j2, j3])
        _db.session.commit()
        yield [j1, j2, j3]


@pytest.fixture
def auth_headers(client, seed_user):
    client.post(
        '/api/v1/auth/login',
        json={'username': 'alice', 'password': 'correctpassword'}
    )
    return {'Content-Type': 'application/json'}
