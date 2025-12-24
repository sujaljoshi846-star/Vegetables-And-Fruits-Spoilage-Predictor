from flask import Blueprint, request, jsonify
import random

predict_bp = Blueprint("predict", __name__)

@predict_bp.route("/", methods=["POST"])
def predict():
    temperature = request.json.get("temperature")
    humidity = request.json.get("humidity")

    score = random.randint(40, 95)

    if score > 75:
        status = "Fresh"
        days = 5
        recommendation = "Store in refrigerator"
    elif score > 50:
        status = "Spoiling"
        days = 2
        recommendation = "Consume soon"
    else:
        status = "Spoiled"
        days = 0
        recommendation = "Do not consume"

    return jsonify({
        "freshness_score": score,
        "status": status,
        "remaining_days": days,
        "recommendation": recommendation
    })
