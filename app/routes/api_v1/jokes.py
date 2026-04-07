from flask import jsonify, current_app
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

        except Exception as e:
        current_app.logger.exception("Failed to retrieve joke count")
        return jsonify({
            "error": {
                "code": "INTERNAL_ERROR",
                "message": str(e)
            }
        }), 500
