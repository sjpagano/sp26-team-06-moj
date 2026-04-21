from functools import wraps

from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required

from app.extensions import db
from app.models import Joke, User

admin_bp = Blueprint('api_v1_admin', __name__, url_prefix='/api/v1/admin')


def admin_required(f):
    """Requires authenticated admin user."""
    @wraps(f)
    @login_required
    def decorated_function(*args, **kwargs):
        if current_user.role != 'admin':
            return jsonify({
                "error": {
                    "code": "FORBIDDEN",
                    "message": "Admin access required."
                }
            }), 403
        return f(*args, **kwargs)
    return decorated_function


@admin_bp.route('/jokes', methods=['GET'])
@admin_required
def admin_get_jokes():
    flagged_filter = request.args.get('flagged')
    query = Joke.query

    if flagged_filter == 'true':
        query = query.filter_by(flagged=True)

    jokes = query.order_by(Joke.id.asc()).all()

    return jsonify({
        "data": {
            "jokes": [
                {
                    "id": joke.id,
                    "text": joke.text,
                    "author": joke.author.username if joke.author else "anonymous",
                    "flagged": joke.flagged,
                    "ai_rating": getattr(joke, 'ai_rating', None)
                }
                for joke in jokes
            ]
        },
        "status": "ok"
    }), 200


@admin_bp.route('/jokes/<int:joke_id>', methods=['DELETE'])
@admin_required
def admin_delete_joke(joke_id):
    joke = Joke.query.get(joke_id)

    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found."
            }
        }), 404

    db.session.delete(joke)
    db.session.commit()

    return '', 204


@admin_bp.route('/jokes/<int:joke_id>/flag', methods=['PATCH'])
@admin_required
def admin_flag_joke(joke_id):
    joke = Joke.query.get(joke_id)

    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found."
            }
        }), 404

    data = request.get_json()

    if data is None or 'flagged' not in data:
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Request must include 'flagged' field."
            }
        }), 422

    joke.flagged = bool(data['flagged'])
    db.session.commit()

    return jsonify({
        "data": {
            "joke": {
                "id": joke.id,
                "flagged": joke.flagged
            }
        },
        "status": "ok"
    }), 200


@admin_bp.route('/users', methods=['GET'])
@admin_required
def admin_get_users():
    users = User.query.order_by(User.id.asc()).all()

    return jsonify({
        "data": {
            "users": [
                {
                    "id": user.id,
                    "username": user.username,
                    "role": user.role,
                    "joke_count": Joke.query.filter_by(submitted_by=user.id).count()
                }
                for user in users
            ]
        },
        "status": "ok"
    }), 200


@admin_bp.route('/users/<int:user_id>/role', methods=['PATCH'])
@admin_required
def admin_update_role(user_id):
    user = User.query.get(user_id)

    if not user:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "User not found."
            }
        }), 404

    data = request.get_json()
    new_role = data.get('role') if data else None

    if new_role not in ('user', 'admin'):
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Role must be 'user' or 'admin'."
            }
        }), 422

    user.role = new_role
    db.session.commit()

    return jsonify({
        "data": {
            "user": {
                "id": user.id,
                "username": user.username,
                "role": user.role
            }
        },
        "status": "ok"
    }), 200
