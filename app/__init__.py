from flask import Flask, jsonify
from flask_login import LoginManager
from flask_migrate import Migrate

from .extensions import db

from logging_config import configure_logging

from flask_cors import CORS

login_manager = LoginManager()




def create_app(config=None):
    app = Flask(__name__)

    CORS(app,
     origins=["http://localhost:5173"],
     supports_credentials=True,
     allow_headers=["Content-Type"],
     methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"])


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

      
    @login_manager.unauthorized_handler
    def unauthorized():
        return jsonify({
            "error": {
                "code": "UNAUTHORIZED",
                "message": "Authentication required."
            }
        }), 401

    
    from .routes.api_v1 import api_v1_bp
    app.register_blueprint(api_v1_bp)
    
    from .routes.auth import auth_bp
    app.register_blueprint(auth_bp)
    
    from .routes.ratings import ratings_bp
    app.register_blueprint(ratings_bp)

   
    return app


@login_manager.user_loader
def load_user(user_id):
    """Called on every request with a valid session cookie.
    Returns the User object, or None if the session is invalid."""
    from .models import User
    return User.query.get(int(user_id))


