from flask import Blueprint, jsonify

api_v1_bp = Blueprint('api_v1', __name__, url_prefix='/api/v1')

from . import jokes  # noqa: E402, F401


@api_v1_bp.errorhandler(404)
def not_found(e):
    return jsonify({
        "error": {
            "code": "NOT_FOUND",
            "message": "The requested resource does not exist."
        }
    }), 404


@api_v1_bp.errorhandler(405)
def method_not_allowed(e):
    return jsonify({
        "error": {
            "code": "METHOD_NOT_ALLOWED",
            "message": "This HTTP method is not supported for this endpoint."
        }
    }), 405
