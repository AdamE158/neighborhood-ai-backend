from flask import Flask, request, jsonify
import os

from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Neighborhood AI backend is running ✅"})

@app.route("/api/report", methods=["POST"])
def report():
    data = request.get_json()
    zipcode = data.get("zipcode", "unknown")

    report = {
        "zipcode": zipcode,
        "crime_score": "Low",
        "school_rating": "8/10",
        "community_sentiment": "Friendly, family-oriented",
        "property_value_trend": "Rising steadily"
    }

    return jsonify(report)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
