from flask import Blueprint, request, jsonify, current_app
from flask_login import current_user

from app.models import db, Joke

jokes_bp = Blueprint('jokes', __name__)


@jokes_bp.route('/jokes', methods=['GET'])
def get_jokes():
    jokes = Joke.query.all()
    return jsonify({
        "status": "ok",
        "data": {
            "jokes": [
                {"id": j.id, "text": j.text}
                for j in jokes
            ]
        }
    }), 200


@jokes_bp.route('/jokes/<int:joke_id>/ratings', methods=['POST'])
def create_rating(joke_id):
    data = request.get_json(silent=True)
    if not data:
        data = request.form.to_dict()

    funniness = int(data.get("funniness", 0))
    appropriateness = int(data.get("appropriateness", 0))
    originality = int(data.get("originality", 0))

    current_app.logger.info(
        "Rating created",
        extra={
            "event": "rating_created",
            "user_id": getattr(current_user, "id", None),
            "joke_id": joke_id,
            "funniness": funniness,
            "appropriateness": appropriateness,
            "originality": originality,
            "endpoint": f"POST /jokes/{joke_id}/ratings",
            "status_code": 201
        }
    )

    return jsonify({
        "status": "created",
        "message": "Rating created"
    }), 201


@jokes_bp.route('/jokes', methods=['PUT', 'DELETE'])
def jokes_invalid():
    return jsonify({
        "status": "error",
        "error": {
            "code": "METHOD_NOT_ALLOWED",
            "message": "Method not allowed"
        }
    }), 405


@jokes_bp.route('/jokes/<int:joke_id>/ratings', methods=['POST'])
def create_rating(joke_id):
    data = request.get_json(silent=True) or request.form

    funniness = int(data.get("funniness", 0))
    appropriateness = int(data.get("appropriateness", 0))
    originality = int(data.get("originality", 0))

    current_app.logger.info(
        "Rating created",
        extra={
            "event": "rating_created",
            "user_id": getattr(current_user, "id", None),
            "joke_id": joke_id,
            "funniness": funniness,
            "appropriateness": appropriateness,
            "originality": originality,
            "endpoint": f"POST /jokes/{joke_id}/ratings",
            "status_code": 201
        }
    )

    return jsonify({
        "status": "created",
        "message": "Rating created"
    }), 201