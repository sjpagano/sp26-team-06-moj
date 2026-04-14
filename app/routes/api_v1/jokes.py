from flask import jsonify, current_app
from app.models import Joke   # adjust if your import path is different

@api_v1_bp.route('/jokes', methods=['GET'])
def get_jokes():
    """Return all jokes with only the fields the frontend needs."""
    try:
        jokes = Joke.query.all()

        response = {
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
        }

        # logging (required)
        current_app.logger.info(
            "Jokes list requested",
            extra={
                "event": "jokes_list_requested",
                "count": len(jokes),
                "endpoint": "GET /api/v1/jokes",
                "status_code": 200
            }
        )

        return jsonify(response), 200

    except Exception as e:
        current_app.logger.error(f"Error in get_jokes: {e}", exc_info=True)
        return jsonify({
            "error": {
                "code": "INTERNAL_ERROR",
                "message": str(e)   # TEMP: expose real error
            }
        }), 500
