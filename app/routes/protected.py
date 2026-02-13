from flask import Blueprint, jsonify
from app.middleware.rate_limiter import token_bucket_limit

protected_bp = Blueprint("protected", __name__)

@protected_bp.route("/api/protected-action", methods=["POST"])
@token_bucket_limit()
def protected_action():
    return jsonify({"message": "Protected action successful"}), 200
