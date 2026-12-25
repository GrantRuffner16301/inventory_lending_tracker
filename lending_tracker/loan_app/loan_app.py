from flask import Blueprint, jsonify
loan_app_dp = Blueprint("loans", __name__)
from lending_tracker.auth_guard import require_auth

@loan_app_dp.route("/loans")
@require_auth
def loans():
    return jsonify({
        "status": "OK", 
        "message": "Under construction. This endpoint coming soon."
    }), 200