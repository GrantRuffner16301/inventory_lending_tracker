from flask import Blueprint, current_app, jsonify
health_bp = Blueprint("health", __name__)

@health_bp.route("/health")
def health():
    return jsonify({
        "status": "OK", 
        "env": current_app.config["APP_ENV_NAME"], 
        "config_class": current_app.config["CONFIG_CLASS_NAME"],
        "message": "Your messages is this:The Lending Tracker API is running successfully."
    }), 200
