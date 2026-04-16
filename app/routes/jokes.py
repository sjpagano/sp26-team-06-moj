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



@jokes_bp.route('/jokes', methods=['POST'])
def create_joke():
    data = request.get_json(silent=True)
    if not data:
        data = request.form.to_dict()

    text = (data.get('text') or data.get('content') or "").strip()

    if not text:
        return jsonify({
            "status": "error",
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Text cannot be empty"
            }
        }), 400

    if len(text) > 500:
        return jsonify({
            "status": "error",
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Text too long"
            }
        }), 400

    joke = Joke(text=text)
    db.session.add(joke)
    db.session.commit()

    return jsonify({
        "status": "created",
        "data": {
            "id": joke.id,
            "text": joke.text
        }
    }), 201



@jokes_bp.route('/jokes/<int:joke_id>/ratings', methods=['POST'])
def create_rating(joke_id):
    data = request.get_json(silent=True)
    if not data:
        data = request.form.to_dict()

    joke = Joke.query.get(joke_id)
    if not joke:
        return jsonify({
            "error": {
                "code": "NOT_FOUND",
                "message": "Joke not found"
            }
        }), 404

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