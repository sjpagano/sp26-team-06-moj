from flask import Blueprint, jsonify, request, current_app
from flask_login import (
    current_user, login_required, login_user, logout_user
)

from app.models import db, User

auth_bp = Blueprint('auth', __name__)


@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json(silent=True) or request.form
    username = data.get('username', '').strip() if data else ''

    if not username:
        return jsonify({'error': 'Username is required'}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({'error': 'Username already exists'}), 409

    user = User(username=username)
    user.set_password(data.get('password', ''))
    db.session.add(user)
    db.session.commit()

    current_app.logger.info(
        "User registered",
        extra={
            "event": "register_success",
            "user_id": user.id,
            "endpoint": "POST /register",
            "status_code": 201
        }
    )

    return jsonify({
        'username': user.username,
        'role': user.role
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True) or request.form
    if not data or 'username' not in data or 'password' not in data:
        current_app.logger.warning(
            "Login failed - invalid request",
            extra={
                "event": "login_failure",
                "attempted_username": data.get("username") if data else None,
                "endpoint": "POST /login",
                "status_code": 400
            }
        )
        return jsonify({'error': 'Invalid request'}), 400

    if not isinstance(data['username'], str) or not isinstance(data['password'], str):
        current_app.logger.warning(
            "Login failed - invalid types",
            extra={
                "event": "login_failure",
                "attempted_username": data.get("username"),
                "endpoint": "POST /login",
                "status_code": 400
            }
        )
        return jsonify({'error': 'Invalid request'}), 400

    user = User.query.filter_by(username=data.get('username')).first()

    if user is None or not user.check_password(data.get('password', '')):
        current_app.logger.warning(
            "Login failed - invalid credentials",
            extra={
                "event": "login_failure",
                "attempted_username": data.get("username"),
                "endpoint": "POST /login",
                "status_code": 401
            }
        )
        return jsonify({'error': 'Invalid credentials'}), 401

    login_user(user)
    current_app.logger.info(
        "Login successful",
        extra={
            "event": "login_success",
            "user_id": user.id,
            "endpoint": "POST /login",
            "status_code": 200
        }
    )
    return jsonify({'message': f'Welcome, {user.username}'}), 200


@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    user_id = current_user.id

    logout_user()

    current_app.logger.info(
        "Logout successful",
        extra={
            "event": "logout",
            "user_id": user_id,
            "endpoint": "POST /logout",
            "status_code": 200
        }
    )

    return jsonify({'message': 'Logged out'}), 200


@auth_bp.route('/admin/users', methods=['GET'])
@login_required
def list_users():
    """List all registered users. Admin only."""
    if current_user.role != 'admin':
        current_app.logger.warning(
            "Unauthorized admin access",
            extra={
                "event": "admin_access_denied",
                "user_id": current_user.id,
                "endpoint": "GET /admin/users",
                "status_code": 403
            }
        )
        return jsonify({'error': 'Forbidden'}), 403

    users = User.query.all()

    current_app.logger.info(
        "Admin viewed users",
        extra={
            "event": "admin_list_users",
            "user_id": current_user.id,
            "endpoint": "GET /admin/users",
            "status_code": 200
        }
    )

    return jsonify([
        {'id': u.id, 'username': u.username, 'role': u.role}
        for u in users
    ])
