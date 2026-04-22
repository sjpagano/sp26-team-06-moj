from flask import jsonify, current_app
from flask_login import login_required, current_user

from app.models import Joke
from . import api_v1_bp


@api_v1_bp.route('/jokes/count', methods=['GET'])
def get_joke_count():
    """Return the total number of jokes in the database."""
    try:
        count = Joke.query.count()

        current_app.logger.info(
            "Joke count requested",
            extra={
                "event": "joke_count_requested",
                "count": count,
                "endpoint": "GET /api/v1/jokes/count",
                "status_code": 200
            }
        )

        return jsonify({
            "data": {"count": count},
            "status": "ok"
        }), 200

    except Exception:
        return jsonify({
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Unable to retrieve joke count."
            }
        }), 500


@api_v1_bp.route('/jokes', methods=['GET'])
@login_required
def get_jokes():
    """Return all unflagged jokes with only the fields the frontend needs."""
    has_submitted = Joke.query.filter_by(submitted_by=current_user.id).count() > 0

    if not has_submitted:
        return jsonify({
            "error": {
                "code": "HAS_NOT_SUBMITTED",
                "message": "Submit a joke before browsing. Leave a penny, take a penny."
            }
        }), 403

    try:
        jokes = Joke.query.filter_by(flagged=False).all()

        current_app.logger.info(
            "Jokes list requested",
            extra={
                "event": "jokes_list_requested",
                "count": len(jokes),
                "endpoint": "GET /api/v1/jokes",
                "status_code": 200
            }
        )

        return jsonify({
            "data": {
                "jokes": [
                    {
                        "id": joke.id,
                        "text": joke.text,
                        "author": joke.author.username if joke.author else "anonymous"
                    }
                    for joke in jokes
                ]
            },
            "status": "ok"
        }), 200
    except Exception:
        return jsonify({
            "error": {
                "code": "INTERNAL_ERROR",
                "message": "Unable to retrieve jokes."
            }
        }), 500
