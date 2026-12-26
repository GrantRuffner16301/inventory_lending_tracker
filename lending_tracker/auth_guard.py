from functools import wraps
from flask import current_app, g, jsonify, request
import jwt


def require_auth(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        authorization = request.headers.get("Authorization", "")
        if not authorization.startswith("Bearer "):
            return jsonify({"code": "UNAUTHORIZED", "message": "A valid Bearer token is required"}), 401

        token = authorization[len("Bearer "):].strip()
        if not token:
            return jsonify({"code": "UNAUTHORIZED", "message": "A valid Bearer token is required"}), 401

        try:
            payload = jwt.decode(
                token,
                current_app.config["JWT_SECRET"],
                algorithms=["HS256"],
            )
            g.user_id = int(payload["sub"])
        except jwt.ExpiredSignatureError:
            return jsonify({
                "code": "UNAUTHORIZED",
                "message": "Your token has expired. Please log in again.",
            }), 401
        except (jwt.InvalidTokenError, KeyError, TypeError, ValueError):
            return jsonify({
                "code": "UNAUTHORIZED",
                "message": "Your token is invalid or malformed. Please log in again.",
            }), 401

        return view(*args, **kwargs)

    return wrapped_view
