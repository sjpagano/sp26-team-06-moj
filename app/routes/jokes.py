from flask import Blueprint, jsonify, request
from flask_login import current_user

from app.models import Joke, db

jokes_bp = Blueprint("jokes", __name__)


@jokes_bp.route("/jokes", methods=["GET"])
def get_jokes():
    jokes = Joke.query.all()

    return jsonify({
        "status": "ok",
        "data": {
            "jokes": [
                {
                    "id": joke.id,
                    "text": joke.text,
                    "author": joke.author.username if joke.author else "anonymous"
                }
                for joke in jokes
            ]
        }
    }), 200


@jokes_bp.route("/jokes", methods=["POST"])
def create_joke():
    data = request.get_json(silent=True)
    if not data:
        data = request.form.to_dict()

    text = (data.get("text") or data.get("content") or "").strip()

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

    submitted_by = current_user.id if current_user.is_authenticated else None

    joke = Joke(text=text, submitted_by=submitted_by, flagged=False)
    db.session.add(joke)
    db.session.commit()

    return jsonify({
        "status": "created",
        "data": {
            "id": joke.id,
            "text": joke.text
        }
    }), 201


@jokes_bp.route("/jokes", methods=["PUT", "DELETE"])
def jokes_invalid():
    return jsonify({
        "status": "error",
        "error": {
            "code": "METHOD_NOT_ALLOWED",
            "message": "Method not allowed"
        }
    }), 405
