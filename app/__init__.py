from flask import Flask, jsonify
from flask_login import LoginManager
from flask_migrate import Migrate

from .extensions import db

from logging_config import configure_logging

from flask_cors import CORS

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

    from .routes.jokes import jokes_bp
    app.register_blueprint(jokes_bp, url_prefix="/api/v1")
   # app.register_blueprint(jokes_bp)

    from .routes.auth import auth_bp
    app.register_blueprint(auth_bp)

    from .routes.ratings import ratings_bp
    app.register_blueprint(ratings_bp)

    from .routes.api_v1 import api_v1_bp
    app.register_blueprint(api_v1_bp)

    return app


@login_manager.user_loader
def load_user(user_id):
    """Called on every request with a valid session cookie.
    Returns the User object, or None if the session is invalid."""
    from .models import User
    return User.query.get(int(user_id))
