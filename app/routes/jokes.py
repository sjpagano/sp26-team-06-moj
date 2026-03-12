from flask import Blueprint, request, jsonify

from app.models import db, Joke


jokes_bp = Blueprint('jokes', __name__)


@jokes_bp.route('/jokes', methods=['GET'])
def get_jokes():
    jokes = Joke.query.all()
    return jsonify({
        'status': 'ok',
        'data': {'jokes': [{'id': j.id, 'text': j.text} for j in jokes]}
    }), 200


@jokes_bp.route('/jokes', methods=['POST'])
def submit_joke():
    data = request.get_json()
    text = data.get('text', '') if data else ''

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

    return jsonify({
        'status': 'created',
        'data': {
            'id': joke.id,
            'text': joke.text
        }
    }), 201
