from flask import Blueprint, current_app, jsonify, request
from flask_login import current_user, login_required

from app.models import Joke, Rating, db

ratings_bp = Blueprint("ratings", __name__)


def get_request_data():
    """Return JSON data if present, otherwise form data."""
    if request.is_json:
        return request.get_json(silent=True) or {}
    return request.form.to_dict()


def validate_rating_payload(data):
    required = ["funniness", "appropriateness", "originality"]

    if not data or not all(field in data for field in required):
        return "All rating fields are required."

    for field in required:
        try:
            value = int(data[field])
        except (TypeError, ValueError):
            return "Each axis must be an integer between 1 and 5."

        if value < 1 or value > 5:
            return "Each axis must be an integer between 1 and 5."

        data[field] = value

    return None


def rating_to_dict(rating):
    return {
        "id": rating.id,
        "joke_id": rating.joke_id,
        "funniness": rating.funniness,
        "appropriateness": rating.appropriateness,
        "originality": rating.originality
    }


@ratings_bp.route("/jokes/<int:joke_id>/ratings", methods=["POST"])
@login_required
def create_rating(joke_id):
    data = get_request_data()

    joke = Joke.query.get(joke_id)
    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found."
            }
        }), 404

    validation_error = validate_rating_payload(data)
    if validation_error:
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": validation_error
            }
        }), 400

    existing = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if existing:
        return jsonify({
            "error": {
                "code": "DUPLICATE_RATING",
                "message": "You have already rated this joke. Use PUT to update."
            }
        }), 409

    rating = Rating(
        user_id=current_user.id,
        joke_id=joke_id,
        funniness=data["funniness"],
        appropriateness=data["appropriateness"],
        originality=data["originality"]
    )

    db.session.add(rating)
    db.session.commit()

    current_app.logger.info(
        "Rating created",
        extra={
            "event": "rating_created",
            "user_id": current_user.id,
            "joke_id": joke_id,
            "rating_id": rating.id,
            "endpoint": "POST /jokes/<id>/ratings",
            "status_code": 201
        }
    )

    return jsonify({
        "data": rating_to_dict(rating),
        "status": "ok"
    }), 201


@ratings_bp.route("/jokes/<int:joke_id>/ratings/me", methods=["GET"])
@login_required
def get_my_rating(joke_id):
    rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if not rating:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Rating not found."
            }
        }), 404

    return jsonify({
        "data": rating_to_dict(rating),
        "status": "ok"
    }), 200


@ratings_bp.route("/jokes/<int:joke_id>/ratings/me", methods=["PUT"])
@login_required
def update_my_rating(joke_id):
    data = get_request_data()

    rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if not rating:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Rating not found."
            }
        }), 404

    validation_error = validate_rating_payload(data)
    if validation_error:
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": validation_error
            }
        }), 400

    rating.funniness = data["funniness"]
    rating.appropriateness = data["appropriateness"]
    rating.originality = data["originality"]

    db.session.commit()

    return jsonify({
        "data": rating_to_dict(rating),
        "status": "ok"
    }), 200
