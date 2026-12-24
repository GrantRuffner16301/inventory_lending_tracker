import re
from flask import Blueprint, jsonify, request
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from werkzeug.security import generate_password_hash
from lending_tracker.extensions import db
from lending_tracker.user_app.model import User

user_app_dp = Blueprint("users", __name__)

def _validation_error(fields):
    return jsonify(
        {
            "code": "VALIDATION_ERROR",
            "message": "Invalid registration data",
            "fields": fields,
        }
    ), 400

@user_app_dp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify(
            {
                "code": "INVALID_JSON",
                "message": "Request body must be valid JSON",
            }
        ), 400
    if not isinstance(data, dict):
        return _validation_error({"body": ["Must be a JSON object"]})

    fields = {}
    username = data.get("username")
    password = data.get("password")

    if username is None:
        fields["username"] = ["Required"]
    elif not isinstance(username, str):
        fields["username"] = ["Must be a string"]
    else:
        username = username.strip()
        if not username:
            fields["username"] = ["Required"]
        else:
            username_errors = []
            if len(username) < 4:
                username_errors.append("Must be at least 4 characters")
            if len(username) > 25:
                username_errors.append("Must be at most 25 characters")
            if username_errors:
                fields["username"] = username_errors

    if password is None:
        fields["password"] = ["Required"]
    elif not isinstance(password, str):
        fields["password"] = ["Must be a string"]
    else:
        password_errors = []
        if len(password) < 6:
            password_errors.append("Must be at least 6 characters")
        if not re.search(r"[a-z]", password):
            password_errors.append("Must contain at least one lowercase letter")
        if not re.search(r"[A-Z]", password):
            password_errors.append("Must contain at least one uppercase letter")
        if not re.search(r"[0-9]", password):
            password_errors.append("Must contain at least one digit")
        if re.search(r"\s", password):
            password_errors.append("Must not contain spaces")
        if password_errors:
            fields["password"] = password_errors

    if fields:
        return _validation_error(fields)

    if db.session.scalar(db.select(User.id).where(User.username == username)):
        return jsonify(
            {
                "code": "USERNAME_TAKEN",
                "message": "Username is already registered",
                "fields": {"username": ["Already taken"]},
            }
        ), 409

    user = User(username=username, password_hash=generate_password_hash(password))
    try:
        db.session.add(user)
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify(
            {
                "code": "USERNAME_TAKEN",
                "message": "Username is already registered",
                "fields": {"username": ["Already taken"]},
            }
        ), 409
    except SQLAlchemyError:
        db.session.rollback()
        return jsonify(
            {
                "code": "INTERNAL_ERROR",
                "message": "Unable to register user",
            }
        ), 500

    return jsonify(
        {
            "code": "USER_CREATED",
            "message": "User registered successfully",
            "user": {
                "id": user.id,
                "username": user.username,
                "created_at": user.created_at.isoformat(),
            },
        }
    ), 201
