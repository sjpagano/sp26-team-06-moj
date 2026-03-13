from flask import Flask
from flask_migrate import Migrate

from .extensions import db


def create_app(config=None):
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///moj.db'

    if config and isinstance(config, dict):
        app.config.update(config)

    db.init_app(app)
    Migrate(app, db)

    from app.routes.jokes import jokes_bp
    app.register_blueprint(jokes_bp)

    return app
