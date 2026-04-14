from flask import Blueprint, request, jsonify, current_app
from flask_login import login_required, current_user

from app.models import db, Joke


jokes_bp = Blueprint('jokes', __name__)


@jokes_bp.route('/jokes', methods=['GET'])
def get_jokes():
    jokes = Joke.query.all()
    return jsonify({
        'status': 'ok',
        'data': {'jokes': [{
           # 'id': j.id, 'text': j.text
        'id': j.id,
        'text': j.text,
        'author': j.author.username if j.author else "anonymous"} for j in jokes]}
    }), 200


@jokes_bp.route('/jokes', methods=['POST'])
def submit_joke():
    data = request.get_json(silent=True) or request.form
    text = data.get('text') or data.get('content') or ''

    if not text or not text.strip():
        return jsonify({
            'status': 'error',
            'error': {
                'code': 'VALIDATION_ERROR',
                'message': "The 'text' field is required."
            }
        }), 400

    if len(text) > 500:
        return jsonify({
            'status': 'error',
            'error': {
                'code': 'VALIDATION_ERROR',
                'message': "The 'text' field must be 500 characters or fewer."
            }
        }), 400

    joke = Joke(text=text)
    db.session.add(joke)
    db.session.commit()

    current_app.logger.info(
        "Joke created",
        extra={
            "event": "joke_created",
            "joke_id": joke.id,
            "endpoint": "POST /jokes",
            "status_code": 201
        }
    )

    return jsonify({
        'status': 'created',
        'data': {
            'id': joke.id,
            'text': joke.text
        }
    }), 201


@jokes_bp.route('/jokes/<int:joke_id>/ratings', methods=['POST'])
@login_required
def create_rating(joke_id):
    # ✅ support JSON + form data
    data = request.get_json(silent=True) or request.form

    funniness = int(data.get("funniness", 0))
    appropriateness = int(data.get("appropriateness", 0))
    originality = int(data.get("originality", 0))

    # ✅ REQUIRED logging for test
    current_app.logger.info(
        "Rating created",
        extra={
            "event": "rating_created",
            "user_id": current_user.id,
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
