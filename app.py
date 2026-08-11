"""
Flask API for the AI Email Assistant Prototype.

Run:
    python app.py

Endpoint:
    POST /draft-reply
    Body (JSON): {"email": "<customer email text>"}
    Response:    {"category": "...", "reply": "...", "mode": "..."}
"""

from flask import Flask, request, jsonify
from email_assistant import draft_reply

app = Flask(__name__)


@app.route("/draft-reply", methods=["POST"])
def draft_reply_endpoint():
    data = request.get_json(silent=True) or {}
    email_text = data.get("email", "")

    if not isinstance(email_text, str) or not email_text.strip():
        return jsonify({"error": "Field 'email' is required and cannot be empty."}), 400

    result = draft_reply(email_text)
    return jsonify(result), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
