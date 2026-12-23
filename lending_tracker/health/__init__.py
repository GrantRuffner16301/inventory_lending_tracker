from flask import Blueprint, current_app, jsonify

health_bp = Blueprint("health", __name__)

@health_bp.route("/health")
def health():
    return jsonify({"status": "ok", "env": current_app.config["APP_ENV_NAME"], "message": "Lending Tracker API is running successfully."}), 200