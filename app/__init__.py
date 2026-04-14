from flask import Flask, jsonify
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_cors import CORS

from .extensions import db
from logging_config import configure_logging


login_manager = LoginManager()
login_manager.unauthorized_handler(
    lambda: (jsonify({'error': 'Unauthorized'}), 401)
)


def create_app(config=None):
    app = Flask(__name__)

    CORS(app, origins=["http://localhost:5173"])

    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///moj.db'
    app.config['SECRET_KEY'] = 'dev-secret-key'

    if config and isinstance(config, dict):
        app.config.update(config)
    elif config:
        app.config.from_object(config)

    db.init_app(app)
    configure_logging(app)
    login_manager.init_app(app)
    Migrate(app, db)

    # ✅ Register blueprints (ONLY here)
    from .routes.api_v1 import api_v1_bp
    app.register_blueprint(api_v1_bp)

    from .routes.auth import auth_bp
    app.register_blueprint(auth_bp)

    from .routes.ratings import ratings_bp
    app.register_blueprint(ratings_bp)

    from .routes.jokes import jokes_bp
    app.register_blueprint(jokes_bp)

    with app.app_context():
        db.create_all()

        if not app.config.get("TESTING"):
            from app.models import Joke, User

            if not Joke.query.first():
                user = User(username="testuser", password_hash="test123")
                db.session.add(user)
                db.session.commit()

                jokes = [
                    Joke(text="Why did the chicken cross the road?", author=user),
                    Joke(text="A priest and a rabbit walk into a bar...", author=user),
                    Joke(text="Why do programmers prefer dark mode?", author=user),
                ]

                db.session.add_all(jokes)
                db.session.commit()

    return app


@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))