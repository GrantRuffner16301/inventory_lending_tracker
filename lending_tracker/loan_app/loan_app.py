from flask import Blueprint, g, jsonify, request
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from lending_tracker.auth_guard import require_auth
from lending_tracker.extensions import db
from lending_tracker.user_app.model import User
from lending_tracker.loan_app.models import InventoryItem

loan_app_dp = Blueprint("loans", __name__)

def _public_user(user):
    return {
        "id": user.id,
        "username": user.username,
        "created_at": user.created_at.isoformat(),
    }

@loan_app_dp.route("/profile", methods=["GET"])
@require_auth
def get_profile():
    try:
        user = db.session.get(User, g.user_id)
        if user is None:
            return jsonify({"code": "USER_NOT_FOUND", "message": "User not found"}), 404
        return jsonify({"user": _public_user(user)}), 200
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"code": "INTERNAL_ERROR", "message": "Unable to load profile"}), 500

@loan_app_dp.route("/profile", methods=["PATCH"])
@require_auth
def update_profile():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"code": "INVALID_JSON", "message": "Request body must be valid JSON"}), 400
    if not isinstance(data, dict):
        return jsonify({"code": "VALIDATION_ERROR", "message": "Invalid profile data", "fields": {"body": ["Must be a JSON object"]}}), 400

    # Only username is mutable. Body fields such as id and password_hash are ignored.
    username = data.get("username")
    if not isinstance(username, str) or not 4 <= len(username.strip()) <= 25:
        return jsonify({
            "code": "VALIDATION_ERROR",
            "message": "Invalid profile data",
            "fields": {"username": ["Must be a string between 4 and 25 characters"]},
        }), 400
    username = username.strip()

    try:
        user = db.session.get(User, g.user_id)
        if user is None:
            return jsonify({"code": "USER_NOT_FOUND", "message": "User not found"}), 404
        existing_id = db.session.scalar(
            db.select(User.id).where(User.username == username, User.id != g.user_id)
        )
        if existing_id is not None:
            return jsonify({"code": "USERNAME_TAKEN", "message": "Username is already registered", "fields": {"username": ["Already taken"]}}), 409
        user.username = username
        db.session.commit()
        return jsonify({"user": _public_user(user)}), 200
    except IntegrityError:
        db.session.rollback()
        return jsonify({"code": "USERNAME_TAKEN", "message": "Username is already registered", "fields": {"username": ["Already taken"]}}), 409
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({"code": "INTERNAL_ERROR", "message": "Unable to update profile"}), 500

@loan_app_dp.route("/loans")
@require_auth
def loans():
    return jsonify({
        "status": "OK", 
        "message": "Under construction. This endpoint coming soon."
    }), 200


@loan_app_dp.route("/complaints", methods=["GET"])
@require_auth
def complaints():
    """Placeholder complaints endpoint restricted to administrators."""
    try:
        user = db.session.get(User, g.user_id)
        if user is None:
            return jsonify({
                "code": "UNAUTHORIZED",
                "message": "The authenticated user account was not found",
            }), 401
        if not user.is_admin:
            return jsonify({
                "code": "FORBIDDEN",
                "message": "Administrator access is required",
            }), 403

        return jsonify({
            "status": "OK",
            "message": "Complaints endpoint is under construction.",
        }), 200
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify({
            "code": "INTERNAL_ERROR",
            "message": "Unable to load complaints",
        }), 500
