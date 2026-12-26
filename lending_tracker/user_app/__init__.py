from flask import Blueprint, jsonify

user_app_dp = Blueprint("users", __name__)

@user_app_dp.route("/register")
def users():
    return jsonify({
        "status": "OK", 
        "message": "register and login routes go here"
    }), 200