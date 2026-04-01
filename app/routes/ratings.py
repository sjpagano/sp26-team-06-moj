from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models.ratings import Rating
from app.models.joke import Joke

ratings_bp = Blueprint('ratings', __name__)


@ratings_bp.route('/jokes/<int:joke_id>/ratings', methods=['POST'])
@login_required
def create_rating(joke_id):
    data = request.get_json()

    joke = Joke.query.get(joke_id)
    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found"
            }
        }), 404

    required = ["funniness", "appropriateness", "originality"]
    if not data or not all(field in data for field in required):
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "All rating fields are required"
            }
        }), 400

    for field in required:
        value = data[field]
        if not isinstance(value, int) or value < 1 or value > 5:
            return jsonify({
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Each axis must be an integer between 1 and 5."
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

    return jsonify({
        "data": {
            "id": rating.id,
            "joke_id": rating.joke_id,
            "funniness": rating.funniness,
            "appropriateness": rating.appropriateness,
            "originality": rating.originality
        },
        "status": "ok"
    }), 201


@ratings_bp.route('/jokes/<int:joke_id>/ratings/me', methods=['GET'])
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
                "message": "Rating not found"
            }
        }), 404

    return jsonify({
        "data": {
            "id": rating.id,
            "joke_id": rating.joke_id,
            "funniness": rating.funniness,
            "appropriateness": rating.appropriateness,
            "originality": rating.originality
        },
        "status": "ok"
    }), 200


@ratings_bp.route('/jokes/<int:joke_id>/ratings/me', methods=['PUT'])
@login_required
def update_my_rating(joke_id):
    data = request.get_json()

    rating = Rating.query.filter_by(
        user_id=current_user.id,
        joke_id=joke_id
    ).first()

    if not rating:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Rating not found"
            }
        }), 404

    required = ["funniness", "appropriateness", "originality"]
    if not data or not all(field in data for field in required):
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "All rating fields are required"
            }
        }), 400

    for field in required:
        value = data[field]
        if not isinstance(value, int) or value < 1 or value > 5:
            return jsonify({
                "error": {
                    "code": "VALIDATION_ERROR",
                    "message": "Each axis must be an integer between 1 and 5."
                }
            }), 400

    rating.funniness = data["funniness"]
    rating.appropriateness = data["appropriateness"]
    rating.originality = data["originality"]

    db.session.commit()

    return jsonify({
        "data": {
            "id": rating.id,
            "joke_id": rating.joke_id,
            "funniness": rating.funniness,
            "appropriateness": rating.appropriateness,
            "originality": rating.originality
        },
        "status": "ok"
    }), 200
