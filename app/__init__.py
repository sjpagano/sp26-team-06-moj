import os

from flask import Flask, jsonify
from flask_cors import CORS
from flask_login import LoginManager
from flask_migrate import Migrate

from .extensions import db
from logging_config import configure_logging


login_manager = LoginManager()


@login_manager.unauthorized_handler
def unauthorized():
    return jsonify({
        "error": {
            "code": "UNAUTHORIZED",
            "message": "Authentication required."
        }
    }), 401


def create_app(config=None):
    app = Flask(__name__)

    CORS(
        app,
        origins=["http://localhost:5173"],
        supports_credentials=True,
        allow_headers=["Content-Type"],
        methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"]
    )

    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get(
        "DATABASE_URL",
        "sqlite:///moj.db"
    )
    app.config["OLLAMA_BASE_URL"] = os.environ.get(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )
    app.config["SECRET_KEY"] = os.environ.get(
        "SECRET_KEY",
        "dev-secret-key"
    )
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    if config and isinstance(config, dict):
        app.config.update(config)
    elif config:
        app.config.from_object(config)

    db.init_app(app)
    configure_logging(app)
    login_manager.init_app(app)
    Migrate(app, db)

    from .routes.api_v1 import api_v1_bp
    app.register_blueprint(api_v1_bp)

    from .routes.api_v1.auth import api_v1_auth_bp
    app.register_blueprint(api_v1_auth_bp)

    from .routes.api_v1.admin import admin_bp
    app.register_blueprint(admin_bp)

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

            try:
                has_jokes = Joke.query.first() is not None
            except Exception:
                has_jokes = True

            if not has_jokes:
                user = User(username="testuser")
                user.set_password("test123")
                db.session.add(user)
                db.session.commit()

                jokes = [
                    Joke(
                        text="Why did the chicken cross the road?",
                        submitted_by=user.id
                    ),
                    Joke(
                        text="A priest and a rabbit walk into a bar...",
                        submitted_by=user.id
                    ),
                    Joke(
                        text="Why do programmers prefer dark mode?",
                        submitted_by=user.id
                    ),
                ]

                db.session.add_all(jokes)
                db.session.commit()

    return app


@login_manager.user_loader
def load_user(user_id):
    from app.models import User
    return User.query.get(int(user_id))
