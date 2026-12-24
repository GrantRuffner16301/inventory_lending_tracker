from flask import Blueprint, jsonify

loan_app_dp = Blueprint("loans", __name__)

@loan_app_dp.route("/loans")
def loans():
    return jsonify({
        "status": "OK", 
        "message": "this is where you add who borrowed what"
    }), 200